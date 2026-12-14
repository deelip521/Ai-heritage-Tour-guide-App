"""Favourites management routes for authenticated users."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.database.session import get_db
from app.models.destination import Favourite, HeritageDestination
from app.models.user import User
from app.schemas.destination import DestinationSummary

router = APIRouter(prefix="/api/favourites", tags=["Favourites"])


@router.get("", response_model=List[DestinationSummary])
def list_favourites(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    rows = (
        db.query(Favourite)
        .filter(Favourite.user_id == current_user.id)
        .order_by(Favourite.created_at.desc())
        .all()
    )
    return [
        DestinationSummary(
            id=r.destination.id,
            slug=r.destination.slug,
            name=r.destination.name,
            country=r.destination.country,
            state=r.destination.state,
            city=r.destination.city,
            latitude=r.destination.latitude,
            longitude=r.destination.longitude,
            category=r.destination.category,
            historical_period=r.destination.historical_period,
            unesco_status=r.destination.unesco_status,
            short_description=r.destination.short_description,
            suggested_duration_hours=r.destination.suggested_duration_hours,
            image_url=r.destination.image_url,
            is_featured=r.destination.is_featured,
            popularity_score=r.destination.popularity_score,
            is_favourite=True,
        )
        for r in rows
        if r.destination is not None
    ]


@router.post("/{destination_id}")
def add_favourite(
    destination_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    dest = db.query(HeritageDestination).filter(HeritageDestination.id == destination_id).first()
    if not dest:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Destination not found.")

    existing = (
        db.query(Favourite)
        .filter(Favourite.user_id == current_user.id, Favourite.destination_id == destination_id)
        .first()
    )
    if existing:
        return {"message": "Already in favourites.", "is_favourite": True, "destination_id": destination_id}

    db.add(Favourite(user_id=current_user.id, destination_id=destination_id))
    db.commit()
    return {"message": "Added to favourites.", "is_favourite": True, "destination_id": destination_id}


@router.delete("/{destination_id}")
def remove_favourite(
    destination_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    fav = (
        db.query(Favourite)
        .filter(Favourite.user_id == current_user.id, Favourite.destination_id == destination_id)
        .first()
    )
    if fav:
        db.delete(fav)
        db.commit()
    return {"message": "Removed from favourites.", "is_favourite": False, "destination_id": destination_id}
