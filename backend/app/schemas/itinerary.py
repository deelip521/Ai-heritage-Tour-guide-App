"""AI Trip Planner / Itinerary schemas."""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class ItineraryGenerateRequest(BaseModel):
    destination: str = Field(..., min_length=2, max_length=160)
    destination_id: Optional[int] = None
    travel_date: Optional[str] = Field(default=None, max_length=40)
    num_days: int = Field(default=2, ge=1, le=14)
    available_hours: float = Field(default=7.0, ge=2.0, le=16.0)
    budget: str = Field(default="Moderate", max_length=80)
    num_travellers: int = Field(default=2, ge=1, le=30)
    interests: List[str] = Field(default_factory=lambda: ["History", "Architecture"])
    travel_pace: str = Field(default="Balanced", max_length=40)
    save_itinerary: bool = True


class ItineraryStopResponse(BaseModel):
    id: Optional[int] = None
    day_number: int
    stop_order: int
    title: str
    description: str
    destination_id: Optional[int] = None
    duration_hours: float
    travel_distance_km: Optional[float] = None
    time_slot: str
    tips: str = ""

    model_config = {"from_attributes": True}


class ItineraryResponse(BaseModel):
    id: Optional[int] = None
    title: str
    destination_name: str
    destination_id: Optional[int] = None
    travel_date: Optional[str] = None
    num_days: int
    available_hours_per_day: float
    budget: str
    num_travellers: int
    interests: List[str]
    travel_pace: str
    overview: str
    practical_tips: List[str]
    estimated_budget_breakdown: str
    mode: str
    gemini_configured: bool = False
    setup_notice: Optional[str] = None
    stops: List[ItineraryStopResponse] = Field(default_factory=list)
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}
