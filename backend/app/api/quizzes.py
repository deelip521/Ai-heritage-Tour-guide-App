"""Heritage Quiz endpoints: list, play, submit with scoring, history, and AI quiz generation."""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, Request, status
from sqlalchemy.orm import Session

from app.ai.gemini_service import ai_service
from app.api.deps import get_current_user, get_optional_user
from app.core.rate_limit import enforce_ai_rate_limit
from app.database.session import get_db
from app.models.destination import HeritageDestination
from app.models.quiz import Quiz, QuizAttempt, QuizQuestion
from app.models.user import User
from app.schemas.quiz import (
    AIQuizGenerateRequest,
    QuizAnswerFeedback,
    QuizAttemptResponse,
    QuizDetail,
    QuizQuestionPublic,
    QuizSubmitRequest,
    QuizSubmitResponse,
    QuizSummary,
)

router = APIRouter(prefix="/api/quizzes", tags=["Heritage Quizzes"])


@router.get("", response_model=List[QuizSummary])
def list_quizzes(
    difficulty: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(Quiz)
    if difficulty and difficulty.lower() != "all":
        query = query.filter(Quiz.difficulty == difficulty.lower())
    quizzes = query.order_by(Quiz.created_at.desc()).all()
    return [
        QuizSummary(
            id=q.id,
            title=q.title,
            description=q.description,
            category=q.category,
            difficulty=q.difficulty,
            destination_id=q.destination_id,
            is_ai_generated=q.is_ai_generated,
            question_count=len(q.questions),
            created_at=q.created_at,
        )
        for q in quizzes
    ]


@router.get("/attempts/me", response_model=List[QuizAttemptResponse])
def my_quiz_attempts(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    attempts = (
        db.query(QuizAttempt)
        .filter(QuizAttempt.user_id == current_user.id)
        .order_by(QuizAttempt.completed_at.desc())
        .all()
    )
    quiz_map = {q.id: q.title for q in db.query(Quiz).all()}
    return [
        QuizAttemptResponse(
            id=a.id,
            quiz_id=a.quiz_id,
            quiz_title=quiz_map.get(a.quiz_id, "Heritage Quiz"),
            score=a.score,
            total_questions=a.total_questions,
            percentage=a.percentage,
            completed_at=a.completed_at,
        )
        for a in attempts
    ]


@router.get("/{quiz_id}", response_model=QuizDetail)
def get_quiz(quiz_id: int, db: Session = Depends(get_db)):
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quiz not found.")
    return QuizDetail(
        id=quiz.id,
        title=quiz.title,
        description=quiz.description,
        category=quiz.category,
        difficulty=quiz.difficulty,
        destination_id=quiz.destination_id,
        is_ai_generated=quiz.is_ai_generated,
        question_count=len(quiz.questions),
        created_at=quiz.created_at,
        questions=[QuizQuestionPublic.model_validate(qq) for qq in quiz.questions],
    )


@router.post("/{quiz_id}/submit", response_model=QuizSubmitResponse)
def submit_quiz(
    quiz_id: int,
    payload: QuizSubmitRequest,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quiz not found.")
    if not quiz.questions:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Quiz has no questions.")

    score = 0
    feedback: List[QuizAnswerFeedback] = []
    answer_records = []

    for q in quiz.questions:
        selected = payload.answers.get(q.id)
        is_correct = selected is not None and int(selected) == q.correct_option_index
        if is_correct:
            score += 1
        feedback.append(
            QuizAnswerFeedback(
                question_id=q.id,
                question_text=q.question_text,
                selected_option_index=selected,
                correct_option_index=q.correct_option_index,
                is_correct=is_correct,
                explanation=q.explanation,
                source_reference=q.source_reference,
            )
        )
        answer_records.append(
            {"question_id": q.id, "selected": selected, "correct": q.correct_option_index, "is_correct": is_correct}
        )

    total = len(quiz.questions)
    percentage = round((score / total) * 100, 1) if total > 0 else 0.0

    attempt_id = None
    if current_user:
        attempt = QuizAttempt(
            user_id=current_user.id,
            quiz_id=quiz.id,
            score=score,
            total_questions=total,
            percentage=percentage,
            answers=answer_records,
        )
        db.add(attempt)
        db.commit()
        db.refresh(attempt)
        attempt_id = attempt.id

    return QuizSubmitResponse(
        attempt_id=attempt_id,
        quiz_id=quiz.id,
        quiz_title=quiz.title,
        score=score,
        total_questions=total,
        percentage=percentage,
        feedback=feedback,
    )


@router.post("/generate", response_model=QuizDetail)
def generate_ai_quiz(
    request: Request,
    payload: AIQuizGenerateRequest,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    """Generate a new interactive quiz grounded in verified heritage content."""
    enforce_ai_rate_limit(request, current_user.id if current_user else None)

    dest = None
    if payload.destination_id:
        dest = db.query(HeritageDestination).filter(HeritageDestination.id == payload.destination_id).first()

    generated = ai_service.generate_quiz_questions(
        db=db,
        topic=payload.topic,
        difficulty=payload.difficulty,
        num_questions=payload.num_questions,
        dest=dest,
    )

    quiz = Quiz(
        title=generated["title"],
        description=generated["description"],
        category=dest.category if dest else "AI Heritage Challenge",
        difficulty=payload.difficulty,
        destination_id=dest.id if dest else None,
        is_ai_generated=True,
    )
    db.add(quiz)
    db.flush()

    for q_item in generated["questions"]:
        options = q_item.get("options", [])
        if len(options) < 2:
            continue
        correct_idx = min(max(0, int(q_item.get("correct_option_index", 0))), len(options) - 1)
        db.add(
            QuizQuestion(
                quiz_id=quiz.id,
                question_text=q_item["question_text"],
                options=options,
                correct_option_index=correct_idx,
                explanation=q_item.get("explanation", "Verified via Heritage Guide Knowledge Base."),
                difficulty=payload.difficulty,
                source_reference=q_item.get("source_reference", "Heritage Guide Knowledge Base"),
            )
        )

    db.commit()
    db.refresh(quiz)

    return QuizDetail(
        id=quiz.id,
        title=quiz.title,
        description=quiz.description,
        category=quiz.category,
        difficulty=quiz.difficulty,
        destination_id=quiz.destination_id,
        is_ai_generated=quiz.is_ai_generated,
        question_count=len(quiz.questions),
        created_at=quiz.created_at,
        questions=[QuizQuestionPublic.model_validate(qq) for qq in quiz.questions],
    )
