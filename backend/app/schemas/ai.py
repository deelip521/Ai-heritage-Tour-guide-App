"""AI Chat and Ask schemas."""

from datetime import datetime
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class ChatReference(BaseModel):
    title: str
    source_name: str
    source_url: str = ""
    excerpt: str = ""


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    session_id: Optional[int] = None
    destination_id: Optional[int] = None
    language: str = Field(default="English", max_length=40)


class ChatMessageResponse(BaseModel):
    id: int
    role: str
    content: str
    references: List[Dict[str, Any]] = Field(default_factory=list)
    mode: str
    created_at: datetime

    model_config = {"from_attributes": True}


class ChatSessionResponse(BaseModel):
    id: int
    title: str
    destination_id: Optional[int] = None
    language: str
    created_at: datetime
    updated_at: datetime
    messages: List[ChatMessageResponse] = Field(default_factory=list)

    model_config = {"from_attributes": True}


class ChatReplyResponse(BaseModel):
    session_id: int
    reply: ChatMessageResponse
    mode: str
    gemini_configured: bool
    setup_notice: Optional[str] = None
    suggested_questions: List[str] = Field(default_factory=list)
    references: List[ChatReference] = Field(default_factory=list)
