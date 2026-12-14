"""Dedicated Gemini AI Service Layer with RAG grounding and transparent Demo Fallback."""

from __future__ import annotations

import json
import re
from typing import Any, Dict, List, Optional
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.knowledge.vector_store import RetrievedChunk, vector_store
from app.models.destination import HeritageDestination

SETUP_NOTICE = (
    "GEMINI_API_KEY is not configured in the backend environment. "
    "Heritage Guide is currently running in Verified Knowledge Demo Mode using preloaded destination records and RAG retrieval. "
    "Add your Google Gemini API key in backend/.env to enable live Gemini AI responses."
)

LANGUAGE_GUIDANCE = {
    "English": "Respond in clear, engaging, accessible English.",
    "Hindi": "Respond naturally in Hindi (Devanagari script), keeping proper monument names clear and readable.",
    "Kannada": "Respond naturally in Kannada (Kannada script), keeping monument and dynasty names clear.",
    "Tamil": "Respond naturally in Tamil (Tamil script).",
    "Telugu": "Respond naturally in Telugu (Telugu script).",
    "Marathi": "Respond naturally in Marathi (Devanagari script).",
    "Bengali": "Respond naturally in Bengali (Bengali script).",
}

DEMO_LANGUAGE_NOTE = {
    "Hindi": "नोट: यह उत्तर सत्यापित हेरिटेज ज्ञान डेटाबेस (Demo Mode) से प्रस्तुत किया गया है। पूर्ण बहुभाषी Gemini AI उत्तरों के लिए backend/.env में GEMINI_API_KEY जोड़ें।\n\n",
    "Kannada": "ಸೂಚನೆ: ಈ ಮಾಹಿತಿಯು ಪರಿಶೀಲಿಸಿದ ಪಾರಂಪರಿಕ ಜ್ಞಾನ ಕೋಶದಿಂದ (Demo Mode) ನೀಡಲಾಗಿದೆ. ಪೂರ್ಣ ಕನ್ನಡ Gemini AI ಸಂವಾದಕ್ಕಾಗಿ backend/.env ನಲ್ಲಿ GEMINI_API_KEY ಸೇರಿಸಿ.\n\n",
    "Tamil": "குறிப்பு: இந்தத் தகவல் சரிபார்க்கப்பட்ட பாரம்பரிய தரவுத்தளத்திலிருந்து (Demo Mode) வழங்கப்படுகிறது.\n\n",
    "Telugu": "గమనిక: ఈ సమాచారం ధృవీకరించబడిన వారసత్వ డేటాబేస్ (Demo Mode) నుండి అందించబడింది.\n\n",
}


class HeritageAIService:
    """Service orchestrating RAG retrieval, Gemini LLM calls, and grounded demo fallbacks."""

    def __init__(self) -> None:
        self.settings = get_settings()

    def _build_destination_context(self, dest: Optional[HeritageDestination]) -> str:
        if not dest:
            return ""
        timeline_str = "; ".join(
            f"{item.get('year', '')}: {item.get('event', '')}"
            for item in (dest.historical_timeline or [])
        )
        facts_str = "; ".join(dest.interesting_facts or [])
        nearby_str = "; ".join(
            f"{n.get('name', '')} ({n.get('distance_km', '?')} km)"
            for n in (dest.nearby_attractions or [])
        )
        return (
            f"PRIMARY DESTINATION RECORD:\n"
            f"Name: {dest.name} ({dest.city}, {dest.state}, {dest.country})\n"
            f"Category: {dest.category} | Period: {dest.historical_period}\n"
            f"UNESCO Status: {dest.unesco_status or 'Not listed as UNESCO World Heritage Site'}\n"
            f"History: {dest.detailed_history}\n"
            f"Architecture: {dest.architecture}\n"
            f"Cultural Significance: {dest.cultural_significance}\n"
            f"Timeline: {timeline_str}\n"
            f"Interesting Facts: {facts_str}\n"
            f"Nearby Attractions: {nearby_str}\n"
            f"Suggested Visit Duration: {dest.suggested_duration_hours} hours\n"
        )

    def _format_references(
        self,
        chunks: List[RetrievedChunk],
        dest: Optional[HeritageDestination] = None,
    ) -> List[Dict[str, str]]:
        refs: List[Dict[str, str]] = []
        seen = set()
        if dest and dest.sources:
            for src in dest.sources:
                title = src.get("title") or src.get("publisher") or dest.name
                url = src.get("url", "")
                key = (title, url)
                if key not in seen:
                    seen.add(key)
                    refs.append(
                        {
                            "title": title,
                            "source_name": src.get("publisher", "Verified Heritage Archive"),
                            "source_url": url,
                            "excerpt": f"Verified record for {dest.name}.",
                        }
                    )

        relevant_chunks = [
            ch
            for ch in chunks
            if (dest is None or ch.destination_id == dest.id or ch.score >= 0.35)
        ]
        for ch in relevant_chunks:
            key = (ch.source_name, ch.source_url)
            if key not in seen:
                seen.add(key)
                refs.append(
                    {
                        "title": ch.source_name,
                        "source_name": ch.source_name,
                        "source_url": ch.source_url,
                        "excerpt": ch.content[:180] + ("..." if len(ch.content) > 180 else ""),
                    }
                )
        return refs[:5]

    def _suggested_questions_for(self, dest: Optional[HeritageDestination]) -> List[str]:
        if dest:
            return [
                f"Who built {dest.name} and during which historical period?",
                f"Explain the architecture and key design features of {dest.name}.",
                f"Create a 2-hour guided walking tour of {dest.name}.",
                f"What are the best places to visit near {dest.name}?",
                f"Tell me interesting historical facts about {dest.name}.",
            ]
        return [
            "Why is Hampi historically important to South Indian architecture?",
            "Compare the rock-cut caves of Ajanta and Ellora.",
            "Explain the Hoysala star-shaped temple architecture of Belur and Halebidu.",
            "Suggest a 3-day heritage tour of Karnataka.",
            "What makes the Taj Mahal an icon of Mughal architecture?",
        ]

    def _find_matching_destination(
        self, db: Session, query: str, destination_id: Optional[int]
    ) -> Optional[HeritageDestination]:
        if destination_id:
            return db.query(HeritageDestination).filter(HeritageDestination.id == destination_id).first()
        q_lower = query.lower()
        destinations = db.query(HeritageDestination).all()
        for dest in destinations:
            if dest.name.lower() in q_lower or dest.city.lower() in q_lower:
                return dest
        return None

    def generate_chat_reply(
        self,
        db: Session,
        user_message: str,
        history: List[Dict[str, str]],
        destination_id: Optional[int] = None,
        language: str = "English",
    ) -> Dict[str, Any]:
        dest = self._find_matching_destination(db, user_message, destination_id)
        chunks = vector_store.retrieve(
            db=db,
            query=user_message,
            destination_id=dest.id if dest else destination_id,
            top_k=5,
        )
        references = self._format_references(chunks, dest)
        suggested_questions = self._suggested_questions_for(dest)

        if self.settings.gemini_configured:
            try:
                reply_text = self._call_gemini_chat(
                    user_message=user_message,
                    history=history,
                    dest=dest,
                    chunks=chunks,
                    language=language,
                )
                return {
                    "content": reply_text,
                    "references": references,
                    "mode": "gemini",
                    "gemini_configured": True,
                    "setup_notice": None,
                    "suggested_questions": suggested_questions,
                }
            except Exception as exc:
                # Graceful fallback if API key is invalid or quota/network error occurs
                demo_text = self._build_demo_chat_reply(user_message, dest, chunks, language)
                return {
                    "content": demo_text,
                    "references": references,
                    "mode": "demo",
                    "gemini_configured": True,
                    "setup_notice": f"Live Gemini call fell back to verified knowledge mode ({type(exc).__name__}).",
                    "suggested_questions": suggested_questions,
                }

        demo_text = self._build_demo_chat_reply(user_message, dest, chunks, language)
        return {
            "content": demo_text,
            "references": references,
            "mode": "demo",
            "gemini_configured": False,
            "setup_notice": SETUP_NOTICE,
            "suggested_questions": suggested_questions,
        }

    def _call_gemini_chat(
        self,
        user_message: str,
        history: List[Dict[str, str]],
        dest: Optional[HeritageDestination],
        chunks: List[RetrievedChunk],
        language: str,
    ) -> str:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=self.settings.GEMINI_API_KEY)
        lang_instruction = LANGUAGE_GUIDANCE.get(
            language, f"Respond clearly in {language}."
        )
        rag_context = "\n\n".join(
            f"[Source: {c.source_name}]\n{c.content}" for c in chunks
        ) or "No matching local chunks retrieved."
        dest_context = self._build_destination_context(dest)

        system_instruction = (
            "You are Heritage Guide, an expert Indian heritage historian, cultural scholar, and professional tour guide. "
            "Rules you MUST follow:\n"
            "1. Ground your answers strictly in the retrieved historical context and verified destination records provided.\n"
            "2. NEVER fabricate historical dates, rulers, inscriptions, or UNESCO statuses. If specific information is not present in the context or established historical consensus, state clearly what is uncertain.\n"
            "3. Structure answers clearly with concise headings or bullet points so tourists and students can read easily.\n"
            "4. Mention cited source names at the end when relevant.\n"
            f"5. Language instruction: {lang_instruction}"
        )

        history_text = "\n".join(
            f"{m['role'].upper()}: {m['content']}" for m in history[-6:]
        )

        prompt = (
            f"{dest_context}\n"
            f"RETRIEVED KNOWLEDGE CONTEXT:\n{rag_context}\n\n"
            f"CONVERSATION HISTORY:\n{history_text or 'None'}\n\n"
            f"VISITOR QUESTION:\n{user_message}"
        )

        response = client.models.generate_content(
            model=self.settings.GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.35,
                max_output_tokens=1200,
            ),
        )
        return (response.text or "").strip() or "I could not generate a response right now. Please try rephrasing your question."

    def _build_demo_chat_reply(
        self,
        user_message: str,
        dest: Optional[HeritageDestination],
        chunks: List[RetrievedChunk],
        language: str,
    ) -> str:
        q = user_message.lower()
        prefix = DEMO_LANGUAGE_NOTE.get(language, "")

        if dest:
            if any(k in q for k in ["tour", "2-hour", "two-hour", "itinerary", "walk", "visit plan"]):
                nearby = ", ".join(n.get("name", "") for n in (dest.nearby_attractions or [])[:3]) or "nearby museum & heritage precinct"
                return (
                    f"{prefix}### 2-Hour Guided Heritage Walk: {dest.name}\n\n"
                    f"**Location:** {dest.city}, {dest.state} ({dest.historical_period})\n\n"
                    f"1. **0:00 – 0:30 | Orientation & Outer Complex:** Begin at the main approach to appreciate the spatial layout and {dest.category.lower()} setting. ({dest.short_description})\n"
                    f"2. **0:30 – 1:15 | Architectural Core:** Examine the signature craftsmanship: {dest.architecture[:340]}...\n"
                    f"3. **1:15 – 1:45 | Historical Narrative & Key Stories:** Reflect on its legacy — {dest.detailed_history[:320]}...\n"
                    f"4. **1:45 – 2:00 | Cultural Context & Next Stops:** Conclude with {nearby}.\n\n"
                    f"**Visitor Tip:** Best time to visit: {dest.visitor_info.get('best_season', 'October to March')}. Suggested total duration: {dest.suggested_duration_hours} hours."
                )

            if any(k in q for k in ["architect", "design", "style", "build", "carv", "material"]):
                return (
                    f"{prefix}### Architecture & Craftsmanship of {dest.name}\n\n"
                    f"{dest.architecture}\n\n"
                    f"**Historical Period:** {dest.historical_period}\n"
                    f"**Category:** {dest.category}"
                    + (f"\n**Recognition:** {dest.unesco_status}" if dest.unesco_status else "")
                )

            if any(k in q for k in ["nearby", "around", "close", "visit next"]):
                nearby_lines = "\n".join(
                    f"- **{n.get('name')}** (~{n.get('distance_km', '?')} km): {n.get('description', '')}"
                    for n in (dest.nearby_attractions or [])
                )
                return (
                    f"{prefix}### Notable Places Near {dest.name}\n\n"
                    f"{nearby_lines or 'Explore the surrounding heritage precinct and local archaeological museum.'}\n\n"
                    f"**Tip:** Plan around {dest.suggested_duration_hours} hours for {dest.name} itself."
                )

            if any(k in q for k in ["fact", "interest", "secret", "unique"]):
                facts = "\n".join(f"- {f}" for f in (dest.interesting_facts or []))
                return (
                    f"{prefix}### Fascinating Verified Facts About {dest.name}\n\n"
                    f"{facts or dest.cultural_significance}"
                )

            # General / who built / why important
            timeline_lines = "\n".join(
                f"- **{t.get('year')}**: {t.get('event')}"
                for t in (dest.historical_timeline or [])[:4]
            )
            return (
                f"{prefix}### {dest.name} — {dest.city}, {dest.state}\n\n"
                f"**Historical Overview ({dest.historical_period}):**\n{dest.detailed_history}\n\n"
                f"**Why It Matters Culturally:**\n{dest.cultural_significance}\n\n"
                + (f"**Key Timeline Milestones:**\n{timeline_lines}\n\n" if timeline_lines else "")
                + (f"**UNESCO Status:** {dest.unesco_status}\n" if dest.unesco_status else "")
            )

        if chunks:
            excerpts = "\n\n".join(
                f"- **{ch.source_name}**: {ch.content}" for ch in chunks[:3]
            )
            return (
                f"{prefix}### Verified Heritage Insights\n\n"
                f"Here is what our verified heritage knowledge archive records for your question:\n\n"
                f"{excerpts}\n\n"
                f"*Would you like to focus on a specific monument such as Hampi, Taj Mahal, Pattadakal, or Ellora Caves?*"
            )

        return (
            f"{prefix}I could not find a verified record in the local knowledge base matching that exact query. "
            "Try asking about a specific monument in our collection (for example: Hampi, Badami Cave Temples, "
            "Belur Chennakeshava Temple, Taj Mahal, Konark Sun Temple, or Ajanta Caves), or configure `GEMINI_API_KEY` for full open-ended Gemini AI guidance."
        )

    def generate_itinerary(
        self,
        db: Session,
        destination_query: str,
        num_days: int,
        available_hours: float,
        budget: str,
        num_travellers: int,
        interests: List[str],
        travel_pace: str,
        travel_date: Optional[str] = None,
    ) -> Dict[str, Any]:
        destinations = db.query(HeritageDestination).all()
        matched_dest = next(
            (
                d
                for d in destinations
                if destination_query.lower() in d.name.lower()
                or destination_query.lower() in d.city.lower()
                or destination_query.lower() in d.state.lower()
            ),
            None,
        )
        related_dests = [
            d
            for d in destinations
            if matched_dest and (d.state == matched_dest.state or d.id == matched_dest.id)
        ] or destinations[:4]

        chunks = vector_store.retrieve(
            db,
            f"{destination_query} {' '.join(interests)} travel architecture",
            destination_id=matched_dest.id if matched_dest else None,
            top_k=5,
        )

        if self.settings.gemini_configured:
            try:
                return self._call_gemini_itinerary(
                    destination_query=destination_query,
                    matched_dest=matched_dest,
                    related_dests=related_dests,
                    chunks=chunks,
                    num_days=num_days,
                    available_hours=available_hours,
                    budget=budget,
                    num_travellers=num_travellers,
                    interests=interests,
                    travel_pace=travel_pace,
                    travel_date=travel_date,
                )
            except Exception:
                pass

        return self._build_demo_itinerary(
            destination_query=destination_query,
            matched_dest=matched_dest,
            related_dests=related_dests,
            num_days=num_days,
            available_hours=available_hours,
            budget=budget,
            num_travellers=num_travellers,
            interests=interests,
            travel_pace=travel_pace,
            travel_date=travel_date,
        )

    def _call_gemini_itinerary(
        self,
        destination_query: str,
        matched_dest: Optional[HeritageDestination],
        related_dests: List[HeritageDestination],
        chunks: List[RetrievedChunk],
        num_days: int,
        available_hours: float,
        budget: str,
        num_travellers: int,
        interests: List[str],
        travel_pace: str,
        travel_date: Optional[str],
    ) -> Dict[str, Any]:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=self.settings.GEMINI_API_KEY)
        dest_list_text = "\n".join(
            f"- {d.name} ({d.city}, {d.state}, {d.category}, {d.suggested_duration_hours}h): {d.short_description}"
            for d in related_dests[:8]
        )
        nearby_text = ""
        if matched_dest and matched_dest.nearby_attractions:
            nearby_text = "Verified nearby attractions:\n" + "\n".join(
                f"- {n.get('name')} ({n.get('distance_km')} km): {n.get('description')}"
                for n in matched_dest.nearby_attractions
            )
        rag_text = "\n".join(f"- {c.content}" for c in chunks)

        prompt = (
            f"Create a realistic, grounded {num_days}-day heritage travel itinerary for '{destination_query}'.\n"
            f"Travel date: {travel_date or 'Flexible'} | Daily hours: {available_hours} | Budget tier: {budget} | "
            f"Travellers: {num_travellers} | Pace: {travel_pace} | Interests: {', '.join(interests)}.\n\n"
            f"Verified destinations available:\n{dest_list_text}\n{nearby_text}\nContext:\n{rag_text}\n\n"
            "Return STRICT valid JSON with this exact schema:\n"
            "{\n"
            '  "title": "string",\n'
            '  "overview": "string",\n'
            '  "estimated_budget_breakdown": "string",\n'
            '  "practical_tips": ["string"],\n'
            '  "stops": [\n'
            "    {\n"
            '      "day_number": 1,\n'
            '      "stop_order": 1,\n'
            '      "title": "string",\n'
            '      "description": "string",\n'
            '      "duration_hours": 2.5,\n'
            '      "travel_distance_km": 4.0,\n'
            '      "time_slot": "Morning (08:30 - 11:00)",\n'
            '      "tips": "string"\n'
            "    }\n"
            "  ]\n"
            "}"
        )

        response = client.models.generate_content(
            model=self.settings.GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction="You are an expert Indian heritage travel planner. Output only valid JSON with accurate, realistic travel logistics and verified heritage places.",
                temperature=0.35,
                response_mime_type="application/json",
            ),
        )
        raw = (response.text or "").strip()
        match = re.search(r"\{.*\}", raw, re.DOTALL)
        parsed = json.loads(match.group(0) if match else raw)

        return {
            "title": parsed.get("title", f"{num_days}-Day {destination_query} Heritage Itinerary"),
            "destination_name": matched_dest.name if matched_dest else destination_query,
            "destination_id": matched_dest.id if matched_dest else None,
            "overview": parsed.get("overview", ""),
            "estimated_budget_breakdown": parsed.get("estimated_budget_breakdown", "Budget estimate varies by season and transport choice."),
            "practical_tips": parsed.get("practical_tips", []),
            "stops": parsed.get("stops", []),
            "mode": "gemini",
            "gemini_configured": True,
            "setup_notice": None,
        }

    def _build_demo_itinerary(
        self,
        destination_query: str,
        matched_dest: Optional[HeritageDestination],
        related_dests: List[HeritageDestination],
        num_days: int,
        available_hours: float,
        budget: str,
        num_travellers: int,
        interests: List[str],
        travel_pace: str,
        travel_date: Optional[str],
    ) -> Dict[str, Any]:
        primary = matched_dest or (related_dests[0] if related_dests else None)
        primary_name = primary.name if primary else destination_query
        stops: List[Dict[str, Any]] = []

        # Budget estimate guide based on transparent per-day ranges in INR
        daily_per_person = {"Budget": 1800, "Moderate": 4200, "Comfort": 8500, "Luxury": 16000}.get(
            budget, 4000
        )
        est_total = daily_per_person * num_days * num_travellers

        pool_items: List[Dict[str, Any]] = []
        if primary:
            pool_items.append(
                {
                    "title": f"{primary.name} — Core Monument Exploration",
                    "description": f"{primary.short_description} Focus on {primary.architecture[:180]}...",
                    "destination_id": primary.id,
                    "duration_hours": min(primary.suggested_duration_hours, max(2.0, available_hours * 0.5)),
                    "travel_distance_km": 0.0,
                    "tips": f"Arrive early for soft light and quieter walkways. {primary.visitor_info.get('timings', '')}",
                }
            )
            for nb in (primary.nearby_attractions or []):
                pool_items.append(
                    {
                        "title": nb.get("name", "Nearby Heritage Site"),
                        "description": nb.get("description", "Explore the historic surrounding precinct."),
                        "destination_id": None,
                        "duration_hours": 1.8,
                        "travel_distance_km": nb.get("distance_km"),
                        "tips": "Carry drinking water and check local ASI/site entry timings.",
                    }
                )
        for other in related_dests:
            if primary and other.id == primary.id:
                continue
            pool_items.append(
                {
                    "title": f"{other.name} ({other.city})",
                    "description": other.short_description,
                    "destination_id": other.id,
                    "duration_hours": min(other.suggested_duration_hours, 3.0),
                    "travel_distance_km": None,
                    "tips": f"Highlights: {', '.join(interests[:2]) or 'Architecture & History'}.",
                }
            )

        if "Local food" in interests or "Culture" in interests:
            pool_items.append(
                {
                    "title": f"Traditional Culinary & Craft Walk in {primary.city if primary else destination_query}",
                    "description": "Experience regional heritage cuisine, handloom traditions, and local artisan markets.",
                    "destination_id": None,
                    "duration_hours": 1.5,
                    "travel_distance_km": 2.5,
                    "tips": "Ask your local heritage guide for verified traditional eateries and GI-tagged crafts.",
                }
            )

        slots = ["Morning (08:30 - 11:30)", "Midday (12:00 - 14:30)", "Late Afternoon (15:30 - 18:00)"]
        stops_per_day = 2 if travel_pace == "Relaxed" else (3 if available_hours >= 7 else 2)
        idx = 0
        for day in range(1, num_days + 1):
            for order in range(1, stops_per_day + 1):
                item = pool_items[idx % len(pool_items)]
                stops.append(
                    {
                        "day_number": day,
                        "stop_order": order,
                        "title": item["title"],
                        "description": item["description"],
                        "destination_id": item["destination_id"],
                        "duration_hours": round(float(item["duration_hours"]), 1),
                        "travel_distance_km": item["travel_distance_km"],
                        "time_slot": slots[(order - 1) % len(slots)],
                        "tips": item["tips"],
                    }
                )
                idx += 1

        return {
            "title": f"{num_days}-Day {primary_name} Heritage Journey",
            "destination_name": primary_name,
            "destination_id": primary.id if primary else None,
            "overview": (
                f"A {travel_pace.lower()}-paced {num_days}-day itinerary tailored around "
                f"{', '.join(interests) if interests else 'Indian heritage'} for {num_travellers} traveller(s)"
                + (f" starting {travel_date}." if travel_date else ".")
            ),
            "estimated_budget_breakdown": (
                f"Indicative {budget} estimate: ~₹{est_total:,} INR total for {num_travellers} traveller(s) "
                f"over {num_days} day(s) (~₹{daily_per_person:,}/person/day covering modest stay, local transport, and ASI monument tickets; actual costs vary by season)."
            ),
            "practical_tips": [
                "Book ASI monument e-tickets online in advance to skip queues at popular sites.",
                "Start outdoor fort and temple visits by 8:00 AM to avoid midday heat and harsh photography glare.",
                "Respect dress codes at living heritage temples and carry valid photo ID.",
                "Use Heritage Guide's Audio Mode on-site for narrated historical walks.",
            ],
            "stops": stops,
            "mode": "demo",
            "gemini_configured": False,
            "setup_notice": SETUP_NOTICE,
        }

    def generate_quiz_questions(
        self,
        db: Session,
        topic: str,
        difficulty: str,
        num_questions: int,
        dest: Optional[HeritageDestination] = None,
    ) -> Dict[str, Any]:
        chunks = vector_store.retrieve(
            db,
            f"{dest.name if dest else topic} history architecture facts",
            destination_id=dest.id if dest else None,
            top_k=6,
        )

        if self.settings.gemini_configured:
            try:
                from google import genai
                from google.genai import types

                client = genai.Client(api_key=self.settings.GEMINI_API_KEY)
                context = self._build_destination_context(dest) + "\n" + "\n".join(
                    f"[{c.source_name}] {c.content}" for c in chunks
                )
                prompt = (
                    f"Generate {num_questions} multiple-choice heritage quiz questions on '{dest.name if dest else topic}' "
                    f"at '{difficulty}' difficulty.\n"
                    f"Use ONLY verified historical facts from the context below:\n{context}\n\n"
                    "Return STRICT JSON:\n"
                    '{"title": "string", "description": "string", "questions": [{"question_text": "string", "options": ["A","B","C","D"], "correct_option_index": 0, "explanation": "string", "source_reference": "string"}]}'
                )
                response = client.models.generate_content(
                    model=self.settings.GEMINI_MODEL,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        system_instruction="You are a careful history educator. Output only valid JSON with factually accurate MCQs.",
                        temperature=0.3,
                        response_mime_type="application/json",
                    ),
                )
                raw = (response.text or "").strip()
                match = re.search(r"\{.*\}", raw, re.DOTALL)
                parsed = json.loads(match.group(0) if match else raw)
                return {
                    "title": parsed.get("title", f"AI Heritage Quiz: {dest.name if dest else topic}"),
                    "description": parsed.get("description", "Quiz generated from verified Heritage Guide knowledge."),
                    "questions": parsed.get("questions", [])[:num_questions],
                    "mode": "gemini",
                }
            except Exception:
                pass

        # Grounded verified fallback generator using database destinations
        pool_dests = [dest] if dest else db.query(HeritageDestination).limit(8).all()
        questions: List[Dict[str, Any]] = []
        for idx in range(num_questions):
            d = pool_dests[idx % len(pool_dests)]
            other_states = [s for s in ["Karnataka", "Uttar Pradesh", "Maharashtra", "Odisha", "Rajasthan", "Delhi", "Tamil Nadu"] if s != d.state]
            if idx % 3 == 0:
                options = [d.state, other_states[0], other_states[1], other_states[2]]
                questions.append(
                    {
                        "question_text": f"In which Indian state or union territory is {d.name} located?",
                        "options": options,
                        "correct_option_index": 0,
                        "explanation": f"{d.name} is located in {d.city}, {d.state} ({d.historical_period}).",
                        "source_reference": f"Heritage Guide Verified Record: {d.name}",
                    }
                )
            elif idx % 3 == 1:
                other_periods = [p for p in ["14th–16th Century CE (Vijayanagara Empire)", "17th Century CE (Mughal Empire)", "7th–8th Century CE (Chalukya Dynasty)", "13th Century CE (Eastern Ganga Dynasty)"] if p != d.historical_period]
                options = [other_periods[0], d.historical_period, other_periods[1], other_periods[2]]
                questions.append(
                    {
                        "question_text": f"Which historical period is primarily associated with {d.name}?",
                        "options": options,
                        "correct_option_index": 1,
                        "explanation": f"{d.name} dates primarily to the {d.historical_period}. {d.short_description}",
                        "source_reference": f"Heritage Guide Verified Record: {d.name}",
                    }
                )
            else:
                other_cats = [c for c in ["Ancient Temples", "Forts and Palaces", "Archaeological Sites", "Historical Monuments"] if c != d.category]
                options = [other_cats[0], other_cats[1], d.category, other_cats[2]]
                questions.append(
                    {
                        "question_text": f"Under which heritage category is {d.name} classified in Heritage Guide?",
                        "options": options,
                        "correct_option_index": 2,
                        "explanation": f"{d.name} is classified under {d.category}. {d.architecture[:180]}",
                        "source_reference": f"Heritage Guide Verified Record: {d.name}",
                    }
                )

        return {
            "title": f"Verified Heritage Quiz: {dest.name if dest else topic}",
            "description": f"Interactive {difficulty} quiz built from verified Heritage Guide destination records.",
            "questions": questions,
            "mode": "demo",
        }


ai_service = HeritageAIService()
