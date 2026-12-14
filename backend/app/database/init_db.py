"""Database initialization, table creation, initial seeding, and RAG indexing."""

from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.security import hash_password
from app.database.session import Base, SessionLocal, engine
from app.database.seed_culture_quizzes import CULTURAL_ARTICLES_SEED, QUIZZES_SEED
from app.database.seed_destinations import DESTINATIONS_SEED
from app.knowledge.vector_store import vector_store
from app.models import (
    CulturalArticle,
    DestinationImage,
    HeritageDestination,
    KnowledgeDocument,
    Quiz,
    QuizQuestion,
    User,
)


def init_database(seed_if_empty: bool = True) -> None:
    """Create all database tables and seed verified initial content idempotently."""
    Base.metadata.create_all(bind=engine)
    if not seed_if_empty:
        return

    db = SessionLocal()
    try:
        _seed_users(db)
        slug_to_dest = _seed_destinations(db)
        _seed_cultural_articles(db, slug_to_dest)
        _seed_quizzes(db)
        _seed_knowledge_documents(db)
    finally:
        db.close()


def _seed_users(db: Session) -> None:
    settings = get_settings()
    admin = db.query(User).filter(User.email == settings.ADMIN_EMAIL).first()
    if not admin:
        admin = User(
            name="Heritage Curator (Admin)",
            email=settings.ADMIN_EMAIL,
            hashed_password=hash_password(settings.ADMIN_PASSWORD),
            role="admin",
            preferred_language="English",
            interests=["Architecture", "History", "Museums"],
            bio="Lead Heritage Guide administrator curating verified historical records.",
        )
        db.add(admin)

    demo_user = db.query(User).filter(User.email == "explorer@heritageguide.in").first()
    if not demo_user:
        demo_user = User(
            name="Aarav Sharma",
            email="explorer@heritageguide.in",
            hashed_password=hash_password("Heritage@123"),
            role="user",
            preferred_language="English",
            interests=["History", "Architecture", "Temples", "Photography"],
            bio="Student and heritage travel enthusiast exploring India's timeless monuments.",
        )
        db.add(demo_user)

    db.commit()


def _seed_destinations(db: Session) -> dict[str, HeritageDestination]:
    existing = {d.slug: d for d in db.query(HeritageDestination).all()}
    if len(existing) >= len(DESTINATIONS_SEED):
        return existing

    for item in DESTINATIONS_SEED:
        if item["slug"] in existing:
            continue
        dest = HeritageDestination(
            slug=item["slug"],
            name=item["name"],
            country=item["country"],
            state=item["state"],
            city=item["city"],
            latitude=item["latitude"],
            longitude=item["longitude"],
            category=item["category"],
            historical_period=item["historical_period"],
            unesco_status=item["unesco_status"],
            short_description=item["short_description"],
            detailed_history=item["detailed_history"],
            architecture=item["architecture"],
            cultural_significance=item["cultural_significance"],
            interesting_facts=item["interesting_facts"],
            historical_timeline=item["historical_timeline"],
            important_events=item["important_events"],
            visitor_info=item["visitor_info"],
            suggested_duration_hours=item["suggested_duration_hours"],
            nearby_attractions=item["nearby_attractions"],
            image_url=item["image_url"],
            sources=item["sources"],
            is_featured=item["is_featured"],
            popularity_score=item["popularity_score"],
        )
        db.add(dest)
        db.flush()
        db.add(
            DestinationImage(
                destination_id=dest.id,
                image_url=item["image_url"],
                caption=f"{item['name']} — {item['city']}, {item['state']}",
                attribution="Wikimedia Commons / Open Heritage Archive",
                display_order=0,
            )
        )
        existing[dest.slug] = dest

    db.commit()
    return existing


def _seed_cultural_articles(db: Session, slug_to_dest: dict[str, HeritageDestination]) -> None:
    if db.query(CulturalArticle).count() > 0:
        return
    for art in CULTURAL_ARTICLES_SEED:
        related_ids = [
            slug_to_dest[s].id
            for s in art.get("related_destination_slugs", [])
            if s in slug_to_dest
        ]
        db.add(
            CulturalArticle(
                slug=art["slug"],
                title=art["title"],
                category=art["category"],
                region=art["region"],
                summary=art["summary"],
                content=art["content"],
                image_url=art["image_url"],
                related_destination_ids=related_ids,
                sources=art["sources"],
            )
        )
    db.commit()


def _seed_quizzes(db: Session) -> None:
    if db.query(Quiz).count() > 0:
        return
    for q_data in QUIZZES_SEED:
        quiz = Quiz(
            title=q_data["title"],
            description=q_data["description"],
            category=q_data["category"],
            difficulty=q_data["difficulty"],
            is_ai_generated=False,
        )
        db.add(quiz)
        db.flush()
        for question in q_data["questions"]:
            db.add(
                QuizQuestion(
                    quiz_id=quiz.id,
                    question_text=question["question_text"],
                    options=question["options"],
                    correct_option_index=question["correct_option_index"],
                    explanation=question["explanation"],
                    difficulty=question["difficulty"],
                    source_reference=question["source_reference"],
                )
            )
    db.commit()


def _seed_knowledge_documents(db: Session) -> None:
    if db.query(KnowledgeDocument).count() > 0:
        return

    destinations = db.query(HeritageDestination).all()
    for dest in destinations:
        source_info = (dest.sources or [{}])[0]
        source_name = source_info.get("publisher") or source_info.get("title") or "Verified Heritage Guide Archive"
        source_url = source_info.get("url", "")
        doc_content = (
            f"{dest.name} is located in {dest.city}, {dest.state}, {dest.country}. "
            f"Historical Period: {dest.historical_period}. Category: {dest.category}. "
            f"UNESCO Status: {dest.unesco_status or 'Not a UNESCO World Heritage Site'}. "
            f"Overview: {dest.short_description} "
            f"History: {dest.detailed_history} "
            f"Architecture: {dest.architecture} "
            f"Cultural Significance: {dest.cultural_significance} "
            f"Interesting Facts: {' '.join(dest.interesting_facts or [])} "
            f"Nearby Attractions: {', '.join(n.get('name', '') for n in (dest.nearby_attractions or []))}."
        )
        doc = KnowledgeDocument(
            title=f"Verified Heritage Dossier: {dest.name}",
            destination_id=dest.id,
            source_name=source_name,
            source_url=source_url,
            content=doc_content,
        )
        db.add(doc)
        db.flush()
        # Use local fast deterministic embeddings on startup so bootstrapping is instant & reliable
        vector_store.index_document(db, doc, force_local=True)

    db.commit()
