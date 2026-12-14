"""Heritage Destination, Image, and Favourite schemas."""

from datetime import datetime
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class DestinationImageSchema(BaseModel):
    id: Optional[int] = None
    image_url: str
    caption: str = ""
    attribution: str = ""
    display_order: int = 0

    model_config = {"from_attributes": True}


class DestinationBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=200)
    slug: Optional[str] = None
    country: str = Field(default="India", max_length=100)
    state: str = Field(..., max_length=120)
    city: str = Field(..., max_length=120)
    latitude: float
    longitude: float
    category: str = Field(..., max_length=100)
    historical_period: str = Field(..., max_length=160)
    unesco_status: Optional[str] = Field(default=None, max_length=200)
    short_description: str
    detailed_history: str
    architecture: str
    cultural_significance: str
    interesting_facts: List[str] = Field(default_factory=list)
    historical_timeline: List[Dict[str, Any]] = Field(default_factory=list)
    important_events: List[str] = Field(default_factory=list)
    visitor_info: Dict[str, Any] = Field(default_factory=dict)
    suggested_duration_hours: float = 2.5
    nearby_attractions: List[Dict[str, Any]] = Field(default_factory=list)
    image_url: str
    sources: List[Dict[str, Any]] = Field(default_factory=list)
    is_featured: bool = False
    popularity_score: int = 80


class DestinationCreate(DestinationBase):
    gallery_images: List[DestinationImageSchema] = Field(default_factory=list)


class DestinationUpdate(BaseModel):
    name: Optional[str] = None
    country: Optional[str] = None
    state: Optional[str] = None
    city: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    category: Optional[str] = None
    historical_period: Optional[str] = None
    unesco_status: Optional[str] = None
    short_description: Optional[str] = None
    detailed_history: Optional[str] = None
    architecture: Optional[str] = None
    cultural_significance: Optional[str] = None
    interesting_facts: Optional[List[str]] = None
    historical_timeline: Optional[List[Dict[str, Any]]] = None
    important_events: Optional[List[str]] = None
    visitor_info: Optional[Dict[str, Any]] = None
    suggested_duration_hours: Optional[float] = None
    nearby_attractions: Optional[List[Dict[str, Any]]] = None
    image_url: Optional[str] = None
    sources: Optional[List[Dict[str, Any]]] = None
    is_featured: Optional[bool] = None
    popularity_score: Optional[int] = None


class DestinationSummary(BaseModel):
    id: int
    slug: str
    name: str
    country: str
    state: str
    city: str
    latitude: float
    longitude: float
    category: str
    historical_period: str
    unesco_status: Optional[str] = None
    short_description: str
    suggested_duration_hours: float
    image_url: str
    is_featured: bool
    popularity_score: int
    is_favourite: bool = False

    model_config = {"from_attributes": True}


class DestinationDetail(DestinationSummary):
    detailed_history: str
    architecture: str
    cultural_significance: str
    interesting_facts: List[str]
    historical_timeline: List[Dict[str, Any]]
    important_events: List[str]
    visitor_info: Dict[str, Any]
    nearby_attractions: List[Dict[str, Any]]
    sources: List[Dict[str, Any]]
    images: List[DestinationImageSchema] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class DestinationListResponse(BaseModel):
    items: List[DestinationSummary]
    total: int
    page: int
    page_size: int
    total_pages: int
    categories: List[str]
    states: List[str]
