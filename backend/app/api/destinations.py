"""Heritage destination discovery, search, filtering, and detail endpoints."""

import math
from datetime import datetime, timezone
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.api.deps import get_optional_user
from app.database.session import get_db
from app.models.destination import Favourite, HeritageDestination, RecentlyExplored
from app.models.user import User
from app.schemas.destination import (
    DestinationDetail,
    DestinationImageSchema,
    DestinationListResponse,
    DestinationSummary,
)

router = APIRouter(prefix="/api/destinations", tags=["Destinations"])


def _get_user_fav_ids(db: Session, user: Optional[User]) -> set[int]:
    if not user:
        return set()
    return {
        row.destination_id
        for row in db.query(Favourite.destination_id).filter(Favourite.user_id == user.id).all()
    }


def _to_summary(d: HeritageDestination, fav_ids: set[int]) -> DestinationSummary:
    return DestinationSummary(
        id=d.id,
        slug=d.slug,
        name=d.name,
        country=d.country,
        state=d.state,
        city=d.city,
        latitude=d.latitude,
        longitude=d.longitude,
        category=d.category,
        historical_period=d.historical_period,
        unesco_status=d.unesco_status,
        short_description=d.short_description,
        suggested_duration_hours=d.suggested_duration_hours,
        image_url=d.image_url,
        is_featured=d.is_featured,
        popularity_score=d.popularity_score,
        is_favourite=d.id in fav_ids,
    )


@router.get("", response_model=DestinationListResponse)
def list_destinations(
    search: Optional[str] = Query(default=None),
    category: Optional[str] = Query(default=None),
    state: Optional[str] = Query(default=None),
    country: Optional[str] = Query(default=None),
    featured: Optional[bool] = Query(default=None),
    sort: str = Query(default="popularity", pattern="^(popularity|name|duration|newest)$"),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=12, ge=1, le=50),
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    """Search, filter, sort, and paginate heritage destinations."""
    query = db.query(HeritageDestination)

    if search and search.strip():
        term = f"%{search.strip()}%"
        query = query.filter(
            or_(
                HeritageDestination.name.ilike(term),
                HeritageDestination.city.ilike(term),
                HeritageDestination.state.ilike(term),
                HeritageDestination.category.ilike(term),
                HeritageDestination.historical_period.ilike(term),
                HeritageDestination.short_description.ilike(term),
            )
        )

    if category and category.strip() and category.lower() != "all":
        if category == "UNESCO World Heritage Sites":
            query = query.filter(
                or_(
                    HeritageDestination.category == category,
                    HeritageDestination.unesco_status.ilike("%UNESCO World Heritage Site%"),
                )
            )
        else:
            query = query.filter(HeritageDestination.category == category)

    if state and state.strip() and state.lower() != "all":
        query = query.filter(HeritageDestination.state == state)

    if country and country.strip() and country.lower() != "all":
        query = query.filter(HeritageDestination.country == country)

    if featured is not None:
        query = query.filter(HeritageDestination.is_featured == featured)

    if sort == "name":
        query = query.order_by(HeritageDestination.name.asc())
    elif sort == "duration":
        query = query.order_by(HeritageDestination.suggested_duration_hours.asc())
    elif sort == "newest":
        query = query.order_by(HeritageDestination.created_at.desc())
    else:
        query = query.order_by(HeritageDestination.popularity_score.desc(), HeritageDestination.name.asc())

    total = query.count()
    total_pages = max(1, math.ceil(total / page_size))
    items = query.offset((page - 1) * page_size).limit(page_size).all()

    fav_ids = _get_user_fav_ids(db, current_user)
    all_cats = sorted({r[0] for r in db.query(HeritageDestination.category).distinct().all()})
    if "UNESCO World Heritage Sites" not in all_cats:
        all_cats.append("UNESCO World Heritage Sites")
    all_states = sorted({r[0] for r in db.query(HeritageDestination.state).distinct().all()})

    return DestinationListResponse(
        items=[_to_summary(d, fav_ids) for d in items],
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
        categories=all_cats,
        states=all_states,
    )


@router.get("/{identifier}", response_model=DestinationDetail)
def get_destination_detail(
    identifier: str,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    """Retrieve complete details for a destination by numeric ID or slug."""
    dest = None
    if identifier.isdigit():
        dest = db.query(HeritageDestination).filter(HeritageDestination.id == int(identifier)).first()
    if not dest:
        dest = db.query(HeritageDestination).filter(HeritageDestination.slug == identifier).first()
    if not dest:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Heritage destination not found.")

    if current_user:
        recent = (
            db.query(RecentlyExplored)
            .filter(
                RecentlyExplored.user_id == current_user.id,
                RecentlyExplored.destination_id == dest.id,
            )
            .first()
        )
        if recent:
            recent.viewed_at = datetime.now(timezone.utc)
        else:
            db.add(RecentlyExplored(user_id=current_user.id, destination_id=dest.id))
        db.commit()

    fav_ids = _get_user_fav_ids(db, current_user)
    return DestinationDetail(
        id=dest.id,
        slug=dest.slug,
        name=dest.name,
        country=dest.country,
        state=dest.state,
        city=dest.city,
        latitude=dest.latitude,
        longitude=dest.longitude,
        category=dest.category,
        historical_period=dest.historical_period,
        unesco_status=dest.unesco_status,
        short_description=dest.short_description,
        detailed_history=dest.detailed_history,
        architecture=dest.architecture,
        cultural_significance=dest.cultural_significance,
        interesting_facts=dest.interesting_facts or [],
        historical_timeline=dest.historical_timeline or [],
        important_events=dest.important_events or [],
        visitor_info=dest.visitor_info or {},
        suggested_duration_hours=dest.suggested_duration_hours,
        nearby_attractions=dest.nearby_attractions or [],
        image_url=dest.image_url,
        sources=dest.sources or [],
        images=[DestinationImageSchema.model_validate(img) for img in dest.images],
        is_featured=dest.is_featured,
        popularity_score=dest.popularity_score,
        is_favourite=dest.id in fav_ids,
        created_at=dest.created_at,
        updated_at=dest.updated_at,
    )
