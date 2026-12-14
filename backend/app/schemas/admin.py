"""Admin and RAG Knowledge Document schemas."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class KnowledgeDocumentCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=240)
    destination_id: Optional[int] = None
    source_name: str = Field(..., min_length=2, max_length=200)
    source_url: str = Field(default="", max_length=500)
    content: str = Field(..., min_length=30)


class KnowledgeDocumentResponse(BaseModel):
    id: int
    title: str
    destination_id: Optional[int] = None
    source_name: str
    source_url: str
    content: str
    chunk_count: int
    is_indexed: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class AdminStatsResponse(BaseModel):
    total_users: int
    total_destinations: int
    total_cultural_articles: int
    total_quizzes: int
    total_quiz_attempts: int
    total_chat_sessions: int
    total_itineraries: int
    total_knowledge_documents: int
    total_knowledge_chunks: int
    gemini_configured: bool
