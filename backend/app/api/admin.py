"""Admin-only routes for managing destinations, articles, RAG documents, quizzes, and stats."""

import re
from typing import List
from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.api.deps import require_admin
from app.core.config import get_settings
from app.database.session import get_db
from app.knowledge.vector_store import vector_store
from app.models import (
    ChatSession,
    CulturalArticle,
    DestinationImage,
    HeritageDestination,
    Itinerary,
    KnowledgeChunk,
    KnowledgeDocument,
    Quiz,
    QuizAttempt,
    QuizQuestion,
    User,
)
from app.schemas.admin import (
    AdminStatsResponse,
    KnowledgeDocumentCreate,
    KnowledgeDocumentResponse,
)
from app.schemas.culture import CulturalArticleCreate, CulturalArticleResponse, CulturalArticleUpdate
from app.schemas.destination import DestinationCreate, DestinationDetail, DestinationImageSchema, DestinationUpdate
from app.schemas.quiz import QuizQuestionAdmin, QuizQuestionCreate

router = APIRouter(prefix="/api/admin", tags=["Admin"])


def _slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "heritage-item"


@router.get("/stats", response_model=AdminStatsResponse)
def get_admin_stats(
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    return AdminStatsResponse(
        total_users=db.query(User).count(),
        total_destinations=db.query(HeritageDestination).count(),
        total_cultural_articles=db.query(CulturalArticle).count(),
        total_quizzes=db.query(Quiz).count(),
        total_quiz_attempts=db.query(QuizAttempt).count(),
        total_chat_sessions=db.query(ChatSession).count(),
        total_itineraries=db.query(Itinerary).count(),
        total_knowledge_documents=db.query(KnowledgeDocument).count(),
        total_knowledge_chunks=db.query(KnowledgeChunk).count(),
        gemini_configured=get_settings().gemini_configured,
    )


@router.post("/destinations", response_model=DestinationDetail, status_code=status.HTTP_201_CREATED)
def create_destination(
    payload: DestinationCreate,
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    slug = payload.slug or _slugify(payload.name)
    if db.query(HeritageDestination).filter(HeritageDestination.slug == slug).first():
        slug = f"{slug}-{db.query(HeritageDestination).count() + 1}"

    dest = HeritageDestination(
        slug=slug,
        name=payload.name,
        country=payload.country,
        state=payload.state,
        city=payload.city,
        latitude=payload.latitude,
        longitude=payload.longitude,
        category=payload.category,
        historical_period=payload.historical_period,
        unesco_status=payload.unesco_status,
        short_description=payload.short_description,
        detailed_history=payload.detailed_history,
        architecture=payload.architecture,
        cultural_significance=payload.cultural_significance,
        interesting_facts=payload.interesting_facts,
        historical_timeline=payload.historical_timeline,
        important_events=payload.important_events,
        visitor_info=payload.visitor_info,
        suggested_duration_hours=payload.suggested_duration_hours,
        nearby_attractions=payload.nearby_attractions,
        image_url=payload.image_url,
        sources=payload.sources,
        is_featured=payload.is_featured,
        popularity_score=payload.popularity_score,
    )
    db.add(dest)
    db.flush()

    db.add(
        DestinationImage(
            destination_id=dest.id,
            image_url=payload.image_url,
            caption=payload.name,
            display_order=0,
        )
    )
    for idx, img in enumerate(payload.gallery_images, start=1):
        db.add(
            DestinationImage(
                destination_id=dest.id,
                image_url=img.image_url,
                caption=img.caption,
                attribution=img.attribution,
                display_order=idx,
            )
        )

    # Auto-create RAG knowledge document for the new destination
    doc = KnowledgeDocument(
        title=f"Verified Heritage Dossier: {dest.name}",
        destination_id=dest.id,
        source_name=(dest.sources[0].get("publisher") if dest.sources else "Admin Verified Entry"),
        source_url=(dest.sources[0].get("url", "") if dest.sources else ""),
        content=f"{dest.name} ({dest.city}, {dest.state}). {dest.detailed_history} Architecture: {dest.architecture} Cultural Significance: {dest.cultural_significance}",
    )
    db.add(doc)
    db.flush()
    vector_store.index_document(db, doc)

    db.commit()
    db.refresh(dest)
    return DestinationDetail(
        **{
            "id": dest.id,
            "slug": dest.slug,
            "name": dest.name,
            "country": dest.country,
            "state": dest.state,
            "city": dest.city,
            "latitude": dest.latitude,
            "longitude": dest.longitude,
            "category": dest.category,
            "historical_period": dest.historical_period,
            "unesco_status": dest.unesco_status,
            "short_description": dest.short_description,
            "detailed_history": dest.detailed_history,
            "architecture": dest.architecture,
            "cultural_significance": dest.cultural_significance,
            "interesting_facts": dest.interesting_facts,
            "historical_timeline": dest.historical_timeline,
            "important_events": dest.important_events,
            "visitor_info": dest.visitor_info,
            "suggested_duration_hours": dest.suggested_duration_hours,
            "nearby_attractions": dest.nearby_attractions,
            "image_url": dest.image_url,
            "sources": dest.sources,
            "images": [DestinationImageSchema.model_validate(i) for i in dest.images],
            "is_featured": dest.is_featured,
            "popularity_score": dest.popularity_score,
            "is_favourite": False,
            "created_at": dest.created_at,
            "updated_at": dest.updated_at,
        }
    )


@router.put("/destinations/{destination_id}", response_model=DestinationDetail)
def update_destination(
    destination_id: int,
    payload: DestinationUpdate,
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    dest = db.query(HeritageDestination).filter(HeritageDestination.id == destination_id).first()
    if not dest:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Destination not found.")

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(dest, field, value)
    db.commit()
    db.refresh(dest)

    return DestinationDetail(
        **{
            "id": dest.id,
            "slug": dest.slug,
            "name": dest.name,
            "country": dest.country,
            "state": dest.state,
            "city": dest.city,
            "latitude": dest.latitude,
            "longitude": dest.longitude,
            "category": dest.category,
            "historical_period": dest.historical_period,
            "unesco_status": dest.unesco_status,
            "short_description": dest.short_description,
            "detailed_history": dest.detailed_history,
            "architecture": dest.architecture,
            "cultural_significance": dest.cultural_significance,
            "interesting_facts": dest.interesting_facts,
            "historical_timeline": dest.historical_timeline,
            "important_events": dest.important_events,
            "visitor_info": dest.visitor_info,
            "suggested_duration_hours": dest.suggested_duration_hours,
            "nearby_attractions": dest.nearby_attractions,
            "image_url": dest.image_url,
            "sources": dest.sources,
            "images": [DestinationImageSchema.model_validate(i) for i in dest.images],
            "is_featured": dest.is_featured,
            "popularity_score": dest.popularity_score,
            "is_favourite": False,
            "created_at": dest.created_at,
            "updated_at": dest.updated_at,
        }
    )


@router.delete("/destinations/{destination_id}")
def delete_destination(
    destination_id: int,
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    dest = db.query(HeritageDestination).filter(HeritageDestination.id == destination_id).first()
    if not dest:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Destination not found.")
    db.delete(dest)
    db.commit()
    return {"message": f"Destination '{dest.name}' deleted."}


@router.post("/culture", response_model=CulturalArticleResponse, status_code=status.HTTP_201_CREATED)
def create_cultural_article(
    payload: CulturalArticleCreate,
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    slug = payload.slug or _slugify(payload.title)
    if db.query(CulturalArticle).filter(CulturalArticle.slug == slug).first():
        slug = f"{slug}-{db.query(CulturalArticle).count() + 1}"

    art = CulturalArticle(
        slug=slug,
        title=payload.title,
        category=payload.category,
        region=payload.region,
        summary=payload.summary,
        content=payload.content,
        image_url=payload.image_url,
        related_destination_ids=payload.related_destination_ids,
        sources=payload.sources,
    )
    db.add(art)
    db.commit()
    db.refresh(art)
    return CulturalArticleResponse.model_validate(art)


@router.put("/culture/{article_id}", response_model=CulturalArticleResponse)
def update_cultural_article(
    article_id: int,
    payload: CulturalArticleUpdate,
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    art = db.query(CulturalArticle).filter(CulturalArticle.id == article_id).first()
    if not art:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Article not found.")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(art, k, v)
    db.commit()
    db.refresh(art)
    return CulturalArticleResponse.model_validate(art)


@router.delete("/culture/{article_id}")
def delete_cultural_article(
    article_id: int,
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    art = db.query(CulturalArticle).filter(CulturalArticle.id == article_id).first()
    if not art:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Article not found.")
    db.delete(art)
    db.commit()
    return {"message": "Cultural article deleted."}


@router.get("/knowledge", response_model=List[KnowledgeDocumentResponse])
def list_knowledge_documents(
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    docs = db.query(KnowledgeDocument).order_by(KnowledgeDocument.created_at.desc()).all()
    return [KnowledgeDocumentResponse.model_validate(d) for d in docs]


@router.post("/knowledge", response_model=KnowledgeDocumentResponse, status_code=status.HTTP_201_CREATED)
def add_knowledge_document(
    payload: KnowledgeDocumentCreate,
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    """Register a verified historical document and index its chunks for RAG retrieval."""
    doc = KnowledgeDocument(
        title=payload.title.strip(),
        destination_id=payload.destination_id,
        source_name=payload.source_name.strip(),
        source_url=payload.source_url.strip(),
        content=payload.content.strip(),
    )
    db.add(doc)
    db.flush()
    vector_store.index_document(db, doc)
    db.refresh(doc)
    return KnowledgeDocumentResponse.model_validate(doc)


@router.post("/knowledge/upload", response_model=KnowledgeDocumentResponse, status_code=status.HTTP_201_CREATED)
async def upload_knowledge_file(
    title: str = Form(...),
    source_name: str = Form(...),
    source_url: str = Form(default=""),
    destination_id: int | None = Form(default=None),
    file: UploadFile = File(...),
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    """Safely upload a UTF-8 .txt or .md historical document (max 1 MB) and index for RAG."""
    allowed_exts = (".txt", ".md")
    filename = (file.filename or "").lower()
    if not filename.endswith(allowed_exts):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only .txt and .md historical text documents are permitted.",
        )

    raw_bytes = await file.read()
    if len(raw_bytes) > 1024 * 1024:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail="Document exceeds 1 MB maximum size.",
        )
    try:
        content = raw_bytes.decode("utf-8").strip()
    except UnicodeDecodeError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File must be valid UTF-8 encoded text.",
        )

    if len(content) < 30:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Document text is too short.")

    doc = KnowledgeDocument(
        title=title.strip(),
        destination_id=destination_id,
        source_name=source_name.strip(),
        source_url=source_url.strip(),
        content=content,
    )
    db.add(doc)
    db.flush()
    vector_store.index_document(db, doc)
    db.refresh(doc)
    return KnowledgeDocumentResponse.model_validate(doc)


@router.delete("/knowledge/{document_id}")
def delete_knowledge_document(
    document_id: int,
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    doc = db.query(KnowledgeDocument).filter(KnowledgeDocument.id == document_id).first()
    if not doc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Knowledge document not found.")
    db.delete(doc)
    db.commit()
    return {"message": "Knowledge document removed."}


@router.get("/quizzes/{quiz_id}/questions", response_model=List[QuizQuestionAdmin])
def list_quiz_questions_admin(
    quiz_id: int,
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    questions = db.query(QuizQuestion).filter(QuizQuestion.quiz_id == quiz_id).all()
    return [QuizQuestionAdmin.model_validate(q) for q in questions]


@router.post("/quizzes/{quiz_id}/questions", response_model=QuizQuestionAdmin, status_code=status.HTTP_201_CREATED)
def add_quiz_question(
    quiz_id: int,
    payload: QuizQuestionCreate,
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quiz not found.")
    if payload.correct_option_index >= len(payload.options):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="correct_option_index out of range.")

    q = QuizQuestion(
        quiz_id=quiz_id,
        question_text=payload.question_text,
        options=payload.options,
        correct_option_index=payload.correct_option_index,
        explanation=payload.explanation,
        difficulty=payload.difficulty,
        source_reference=payload.source_reference,
    )
    db.add(q)
    db.commit()
    db.refresh(q)
    return QuizQuestionAdmin.model_validate(q)


@router.delete("/quizzes/questions/{question_id}")
def delete_quiz_question(
    question_id: int,
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    q = db.query(QuizQuestion).filter(QuizQuestion.id == question_id).first()
    if not q:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Question not found.")
    db.delete(q)
    db.commit()
    return {"message": "Question deleted."}
