"""Cultural Discovery articles endpoints."""

from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.culture import CulturalArticle
from app.models.destination import HeritageDestination

router = APIRouter(prefix="/api/culture", tags=["Cultural Discovery"])


@router.get("")
def list_cultural_articles(
    category: Optional[str] = Query(default=None),
    search: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(CulturalArticle)
    if category and category.lower() != "all":
        query = query.filter(CulturalArticle.category == category)
    if search and search.strip():
        t = f"%{search.strip()}%"
        query = query.filter(
            CulturalArticle.title.ilike(t)
            | CulturalArticle.summary.ilike(t)
            | CulturalArticle.region.ilike(t)
        )
    articles = query.order_by(CulturalArticle.created_at.desc()).all()
    all_cats = sorted({r[0] for r in db.query(CulturalArticle.category).distinct().all()})

    # Build lookup map for related destinations
    dest_map = {
        d.id: {"id": d.id, "slug": d.slug, "name": d.name, "city": d.city, "state": d.state, "image_url": d.image_url}
        for d in db.query(HeritageDestination).all()
    }

    items = []
    for art in articles:
        items.append(
            {
                "id": art.id,
                "slug": art.slug,
                "title": art.title,
                "category": art.category,
                "region": art.region,
                "summary": art.summary,
                "content": art.content,
                "image_url": art.image_url,
                "related_destination_ids": art.related_destination_ids or [],
                "related_destinations": [
                    dest_map[did] for did in (art.related_destination_ids or []) if did in dest_map
                ],
                "sources": art.sources or [],
                "created_at": art.created_at,
                "updated_at": art.updated_at,
            }
        )
    return {"items": items, "categories": all_cats}


@router.get("/{identifier}")
def get_cultural_article(identifier: str, db: Session = Depends(get_db)):
    art = None
    if identifier.isdigit():
        art = db.query(CulturalArticle).filter(CulturalArticle.id == int(identifier)).first()
    if not art:
        art = db.query(CulturalArticle).filter(CulturalArticle.slug == identifier).first()
    if not art:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cultural article not found.")

    dest_map = {
        d.id: {"id": d.id, "slug": d.slug, "name": d.name, "city": d.city, "state": d.state, "image_url": d.image_url}
        for d in db.query(HeritageDestination).all()
    }
    return {
        "id": art.id,
        "slug": art.slug,
        "title": art.title,
        "category": art.category,
        "region": art.region,
        "summary": art.summary,
        "content": art.content,
        "image_url": art.image_url,
        "related_destination_ids": art.related_destination_ids or [],
        "related_destinations": [
            dest_map[did] for did in (art.related_destination_ids or []) if did in dest_map
        ],
        "sources": art.sources or [],
        "created_at": art.created_at,
        "updated_at": art.updated_at,
    }
