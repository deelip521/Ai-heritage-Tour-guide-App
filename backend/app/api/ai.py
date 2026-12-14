"""AI Heritage Guide chat, Q&A, session history, and AI Trip Planner routes."""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from app.ai.gemini_service import SETUP_NOTICE, ai_service
from app.api.deps import get_current_user, get_optional_user
from app.core.config import get_settings
from app.core.rate_limit import enforce_ai_rate_limit
from app.database.session import get_db
from app.models.chat import ChatMessage, ChatSession
from app.models.destination import HeritageDestination
from app.models.itinerary import Itinerary, ItineraryStop
from app.models.user import User
from app.schemas.ai import (
    ChatMessageResponse,
    ChatReference,
    ChatReplyResponse,
    ChatRequest,
    ChatSessionResponse,
)
from app.schemas.itinerary import (
    ItineraryGenerateRequest,
    ItineraryResponse,
    ItineraryStopResponse,
)

router = APIRouter(prefix="/api/ai", tags=["AI Heritage Guide & Trip Planner"])


@router.get("/status")
def ai_status():
    """Report whether live Google Gemini API credentials are configured on the server."""
    settings = get_settings()
    return {
        "gemini_configured": settings.gemini_configured,
        "model": settings.GEMINI_MODEL if settings.gemini_configured else "verified-knowledge-demo",
        "setup_notice": None if settings.gemini_configured else SETUP_NOTICE,
        "supported_languages": [
            "English",
            "Hindi",
            "Kannada",
            "Tamil",
            "Telugu",
            "Marathi",
            "Bengali",
        ],
    }


def _handle_chat_turn(
    request: Request,
    payload: ChatRequest,
    db: Session,
    current_user: Optional[User],
) -> ChatReplyResponse:
    enforce_ai_rate_limit(request, current_user.id if current_user else None)

    session: Optional[ChatSession] = None
    if payload.session_id:
        session = db.query(ChatSession).filter(ChatSession.id == payload.session_id).first()
        if session and session.user_id and (not current_user or session.user_id != current_user.id):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied to this chat session.")

    if not session:
        dest_name = None
        if payload.destination_id:
            d = db.query(HeritageDestination).filter(HeritageDestination.id == payload.destination_id).first()
            dest_name = d.name if d else None
        title = f"{dest_name} Guide" if dest_name else payload.message[:60]
        session = ChatSession(
            user_id=current_user.id if current_user else None,
            destination_id=payload.destination_id,
            title=title,
            language=payload.language,
        )
        db.add(session)
        db.flush()
    else:
        session.language = payload.language
        if payload.destination_id and not session.destination_id:
            session.destination_id = payload.destination_id

    history = [
        {"role": m.role, "content": m.content}
        for m in db.query(ChatMessage)
        .filter(ChatMessage.session_id == session.id)
        .order_by(ChatMessage.created_at.asc())
        .all()
    ]

    user_msg = ChatMessage(
        session_id=session.id,
        role="user",
        content=payload.message.strip(),
        references=[],
        mode="user",
    )
    db.add(user_msg)
    db.flush()

    ai_result = ai_service.generate_chat_reply(
        db=db,
        user_message=payload.message.strip(),
        history=history,
        destination_id=payload.destination_id or session.destination_id,
        language=payload.language,
    )

    assistant_msg = ChatMessage(
        session_id=session.id,
        role="assistant",
        content=ai_result["content"],
        references=ai_result["references"],
        mode=ai_result["mode"],
    )
    db.add(assistant_msg)
    db.commit()
    db.refresh(assistant_msg)

    refs = [ChatReference(**r) for r in ai_result["references"]]
    return ChatReplyResponse(
        session_id=session.id,
        reply=ChatMessageResponse.model_validate(assistant_msg),
        mode=ai_result["mode"],
        gemini_configured=ai_result["gemini_configured"],
        setup_notice=ai_result["setup_notice"],
        suggested_questions=ai_result["suggested_questions"],
        references=refs,
    )


@router.post("/chat", response_model=ChatReplyResponse)
def ai_chat(
    request: Request,
    payload: ChatRequest,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    """Multi-turn conversational AI Heritage Guide with RAG grounding."""
    return _handle_chat_turn(request, payload, db, current_user)


@router.post("/ask", response_model=ChatReplyResponse)
def ai_ask(
    request: Request,
    payload: ChatRequest,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    """Natural language Q&A alias backed by the same RAG-grounded Heritage Guide."""
    return _handle_chat_turn(request, payload, db, current_user)


@router.get("/sessions", response_model=List[ChatSessionResponse])
def list_chat_sessions(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    sessions = (
        db.query(ChatSession)
        .filter(ChatSession.user_id == current_user.id)
        .order_by(ChatSession.updated_at.desc())
        .limit(25)
        .all()
    )
    return [ChatSessionResponse.model_validate(s) for s in sessions]


@router.get("/sessions/{session_id}", response_model=ChatSessionResponse)
def get_chat_session(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    session = db.query(ChatSession).filter(ChatSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Chat session not found.")
    if session.user_id and (not current_user or session.user_id != current_user.id):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to view this session.")
    return ChatSessionResponse.model_validate(session)


@router.post("/itinerary", response_model=ItineraryResponse)
def generate_itinerary(
    request: Request,
    payload: ItineraryGenerateRequest,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    """Generate a personalized day-wise heritage itinerary using Gemini or verified demo planner."""
    enforce_ai_rate_limit(request, current_user.id if current_user else None)

    result = ai_service.generate_itinerary(
        db=db,
        destination_query=payload.destination.strip(),
        num_days=payload.num_days,
        available_hours=payload.available_hours,
        budget=payload.budget,
        num_travellers=payload.num_travellers,
        interests=payload.interests,
        travel_pace=payload.travel_pace,
        travel_date=payload.travel_date,
    )

    saved_id = None
    created_at = None
    if current_user and payload.save_itinerary:
        itinerary = Itinerary(
            user_id=current_user.id,
            title=result["title"],
            destination_name=result["destination_name"],
            destination_id=result.get("destination_id"),
            travel_date=payload.travel_date,
            num_days=payload.num_days,
            available_hours_per_day=payload.available_hours,
            budget=payload.budget,
            num_travellers=payload.num_travellers,
            interests=payload.interests,
            travel_pace=payload.travel_pace,
            overview=result["overview"],
            practical_tips=result["practical_tips"],
            estimated_budget_breakdown=result["estimated_budget_breakdown"],
            mode=result["mode"],
        )
        db.add(itinerary)
        db.flush()
        for stop in result["stops"]:
            db.add(
                ItineraryStop(
                    itinerary_id=itinerary.id,
                    day_number=int(stop.get("day_number", 1)),
                    stop_order=int(stop.get("stop_order", 1)),
                    title=stop.get("title", "Heritage Stop"),
                    description=stop.get("description", ""),
                    destination_id=stop.get("destination_id"),
                    duration_hours=float(stop.get("duration_hours", 2.0)),
                    travel_distance_km=stop.get("travel_distance_km"),
                    time_slot=stop.get("time_slot", "Morning"),
                    tips=stop.get("tips", ""),
                )
            )
        db.commit()
        db.refresh(itinerary)
        saved_id = itinerary.id
        created_at = itinerary.created_at

    return ItineraryResponse(
        id=saved_id,
        title=result["title"],
        destination_name=result["destination_name"],
        destination_id=result.get("destination_id"),
        travel_date=payload.travel_date,
        num_days=payload.num_days,
        available_hours_per_day=payload.available_hours,
        budget=payload.budget,
        num_travellers=payload.num_travellers,
        interests=payload.interests,
        travel_pace=payload.travel_pace,
        overview=result["overview"],
        practical_tips=result["practical_tips"],
        estimated_budget_breakdown=result["estimated_budget_breakdown"],
        mode=result["mode"],
        gemini_configured=result["gemini_configured"],
        setup_notice=result["setup_notice"],
        stops=[ItineraryStopResponse(**s) for s in result["stops"]],
        created_at=created_at,
    )


@router.get("/itineraries", response_model=List[ItineraryResponse])
def list_saved_itineraries(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    rows = (
        db.query(Itinerary)
        .filter(Itinerary.user_id == current_user.id)
        .order_by(Itinerary.created_at.desc())
        .all()
    )
    return [
        ItineraryResponse(
            id=it.id,
            title=it.title,
            destination_name=it.destination_name,
            destination_id=it.destination_id,
            travel_date=it.travel_date,
            num_days=it.num_days,
            available_hours_per_day=it.available_hours_per_day,
            budget=it.budget,
            num_travellers=it.num_travellers,
            interests=it.interests,
            travel_pace=it.travel_pace,
            overview=it.overview,
            practical_tips=it.practical_tips,
            estimated_budget_breakdown=it.estimated_budget_breakdown,
            mode=it.mode,
            gemini_configured=get_settings().gemini_configured,
            stops=[ItineraryStopResponse.model_validate(s) for s in it.stops],
            created_at=it.created_at,
        )
        for it in rows
    ]


@router.delete("/itineraries/{itinerary_id}")
def delete_itinerary(
    itinerary_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    it = db.query(Itinerary).filter(Itinerary.id == itinerary_id, Itinerary.user_id == current_user.id).first()
    if not it:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Itinerary not found.")
    db.delete(it)
    db.commit()
    return {"message": "Itinerary deleted."}
