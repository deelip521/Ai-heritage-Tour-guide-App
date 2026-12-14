"""Cultural Discovery Article schemas."""

from datetime import datetime
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class CulturalArticleBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=220)
    slug: Optional[str] = None
    category: str = Field(..., max_length=100)
    region: str = Field(default="Pan-Indian", max_length=120)
    summary: str
    content: str
    image_url: str
    related_destination_ids: List[int] = Field(default_factory=list)
    sources: List[Dict[str, Any]] = Field(default_factory=list)


class CulturalArticleCreate(CulturalArticleBase):
    pass


class CulturalArticleUpdate(BaseModel):
    title: Optional[str] = None
    category: Optional[str] = None
    region: Optional[str] = None
    summary: Optional[str] = None
    content: Optional[str] = None
    image_url: Optional[str] = None
    related_destination_ids: Optional[List[int]] = None
    sources: Optional[List[Dict[str, Any]]] = None


class CulturalArticleResponse(CulturalArticleBase):
    id: int
    slug: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
