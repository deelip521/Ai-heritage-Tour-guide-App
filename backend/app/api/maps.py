"""Interactive Heritage Map and Haversine nearby-attractions routes."""

import math
from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.destination import HeritageDestination

router = APIRouter(prefix="/api/maps", tags=["Interactive Maps"])


def _haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0
    p1 = math.radians(lat1)
    p2 = math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return round(2 * r * math.atan2(math.sqrt(a), math.sqrt(1 - a)), 2)


@router.get("/locations")
def get_map_locations(
    search: Optional[str] = Query(default=None),
    category: Optional[str] = Query(default=None),
    state: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    """Return heritage destination markers for Leaflet / OpenStreetMap rendering."""
    query = db.query(HeritageDestination)
    if search and search.strip():
        t = f"%{search.strip()}%"
        query = query.filter(
            HeritageDestination.name.ilike(t)
            | HeritageDestination.city.ilike(t)
            | HeritageDestination.state.ilike(t)
        )
    if category and category.lower() != "all":
        query = query.filter(HeritageDestination.category == category)
    if state and state.lower() != "all":
        query = query.filter(HeritageDestination.state == state)

    destinations = query.order_by(HeritageDestination.popularity_score.desc()).all()
    return {
        "locations": [
            {
                "id": d.id,
                "slug": d.slug,
                "name": d.name,
                "city": d.city,
                "state": d.state,
                "country": d.country,
                "category": d.category,
                "historical_period": d.historical_period,
                "unesco_status": d.unesco_status,
                "latitude": d.latitude,
                "longitude": d.longitude,
                "short_description": d.short_description,
                "image_url": d.image_url,
                "nearby_attractions": d.nearby_attractions or [],
                "google_maps_url": f"https://www.google.com/maps/search/?api=1&query={d.latitude},{d.longitude}",
                "osm_url": f"https://www.openstreetmap.org/?mlat={d.latitude}&mlon={d.longitude}#map=14/{d.latitude}/{d.longitude}",
            }
            for d in destinations
        ]
    }


@router.get("/nearby")
def get_nearby_heritage(
    lat: float = Query(..., ge=-90, le=90),
    lon: float = Query(..., ge=-180, le=180),
    radius_km: float = Query(default=500.0, ge=1, le=3000),
    limit: int = Query(default=10, ge=1, le=25),
    db: Session = Depends(get_db),
):
    """Find nearest heritage destinations using browser geolocation coordinates."""
    destinations = db.query(HeritageDestination).all()
    results = []
    for d in destinations:
        dist = _haversine_km(lat, lon, d.latitude, d.longitude)
        if dist <= radius_km:
            results.append(
                {
                    "id": d.id,
                    "slug": d.slug,
                    "name": d.name,
                    "city": d.city,
                    "state": d.state,
                    "category": d.category,
                    "latitude": d.latitude,
                    "longitude": d.longitude,
                    "distance_km": dist,
                    "image_url": d.image_url,
                    "short_description": d.short_description,
                    "google_maps_url": f"https://www.google.com/maps/dir/?api=1&origin={lat},{lon}&destination={d.latitude},{d.longitude}",
                }
            )
    results.sort(key=lambda x: x["distance_km"])
    return {"user_coordinates": {"lat": lat, "lon": lon}, "nearby": results[:limit]}
