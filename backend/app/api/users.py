"""User profile and personalized dashboard endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.database.session import get_db
from app.models.destination import Favourite, RecentlyExplored
from app.models.itinerary import Itinerary
from app.models.quiz import Quiz, QuizAttempt
from app.models.user import User
from app.schemas.auth import UserResponse, UserUpdate
from app.schemas.destination import DestinationSummary
from app.schemas.itinerary import ItineraryResponse, ItineraryStopResponse
from app.schemas.quiz import QuizAttemptResponse

router = APIRouter(prefix="/api/users", tags=["Users"])


@router.get("/profile", response_model=UserResponse)
def get_profile(current_user: User = Depends(get_current_user)):
    return UserResponse.model_validate(current_user)


@router.put("/profile", response_model=UserResponse)
def update_profile(
    payload: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if payload.name is not None:
        current_user.name = payload.name.strip()
    if payload.preferred_language is not None:
        current_user.preferred_language = payload.preferred_language
    if payload.interests is not None:
        current_user.interests = payload.interests
    if payload.bio is not None:
        current_user.bio = payload.bio.strip()
    db.commit()
    db.refresh(current_user)
    return UserResponse.model_validate(current_user)


@router.get("/dashboard")
def get_dashboard(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Aggregate favourites, recently explored monuments, saved itineraries, and quiz scores."""
    fav_rows = (
        db.query(Favourite)
        .filter(Favourite.user_id == current_user.id)
        .order_by(Favourite.created_at.desc())
        .all()
    )
    fav_ids = {f.destination_id for f in fav_rows}
    favourites = [
        DestinationSummary(
            **{
                "id": f.destination.id,
                "slug": f.destination.slug,
                "name": f.destination.name,
                "country": f.destination.country,
                "state": f.destination.state,
                "city": f.destination.city,
                "latitude": f.destination.latitude,
                "longitude": f.destination.longitude,
                "category": f.destination.category,
                "historical_period": f.destination.historical_period,
                "unesco_status": f.destination.unesco_status,
                "short_description": f.destination.short_description,
                "suggested_duration_hours": f.destination.suggested_duration_hours,
                "image_url": f.destination.image_url,
                "is_featured": f.destination.is_featured,
                "popularity_score": f.destination.popularity_score,
                "is_favourite": True,
            }
        )
        for f in fav_rows
        if f.destination is not None
    ]

    recent_rows = (
        db.query(RecentlyExplored)
        .filter(RecentlyExplored.user_id == current_user.id)
        .order_by(RecentlyExplored.viewed_at.desc())
        .limit(8)
        .all()
    )
    recently_explored = [
        DestinationSummary(
            **{
                "id": r.destination.id,
                "slug": r.destination.slug,
                "name": r.destination.name,
                "country": r.destination.country,
                "state": r.destination.state,
                "city": r.destination.city,
                "latitude": r.destination.latitude,
                "longitude": r.destination.longitude,
                "category": r.destination.category,
                "historical_period": r.destination.historical_period,
                "unesco_status": r.destination.unesco_status,
                "short_description": r.destination.short_description,
                "suggested_duration_hours": r.destination.suggested_duration_hours,
                "image_url": r.destination.image_url,
                "is_featured": r.destination.is_featured,
                "popularity_score": r.destination.popularity_score,
                "is_favourite": r.destination.id in fav_ids,
            }
        )
        for r in recent_rows
        if r.destination is not None
    ]

    itineraries_rows = (
        db.query(Itinerary)
        .filter(Itinerary.user_id == current_user.id)
        .order_by(Itinerary.created_at.desc())
        .all()
    )
    saved_itineraries = [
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
            stops=[ItineraryStopResponse.model_validate(s) for s in it.stops],
            created_at=it.created_at,
        )
        for it in itineraries_rows
    ]

    attempt_rows = (
        db.query(QuizAttempt)
        .filter(QuizAttempt.user_id == current_user.id)
        .order_by(QuizAttempt.completed_at.desc())
        .all()
    )
    quiz_map = {q.id: q.title for q in db.query(Quiz).all()}
    quiz_scores = [
        QuizAttemptResponse(
            id=a.id,
            quiz_id=a.quiz_id,
            quiz_title=quiz_map.get(a.quiz_id, "Heritage Quiz"),
            score=a.score,
            total_questions=a.total_questions,
            percentage=a.percentage,
            completed_at=a.completed_at,
        )
        for a in attempt_rows
    ]

    return {
        "user": UserResponse.model_validate(current_user),
        "favourites": favourites,
        "recently_explored": recently_explored,
        "saved_itineraries": saved_itineraries,
        "quiz_scores": quiz_scores,
    }
