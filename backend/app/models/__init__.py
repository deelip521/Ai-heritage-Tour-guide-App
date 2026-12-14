"""Import all ORM models so Base.metadata knows about every table."""

from app.models.user import User
from app.models.destination import (
    HeritageDestination,
    DestinationImage,
    Favourite,
    RecentlyExplored,
)
from app.models.chat import ChatSession, ChatMessage
from app.models.itinerary import Itinerary, ItineraryStop
from app.models.quiz import Quiz, QuizQuestion, QuizAttempt
from app.models.culture import CulturalArticle
from app.models.knowledge import KnowledgeDocument, KnowledgeChunk

__all__ = [
    "User",
    "HeritageDestination",
    "DestinationImage",
    "Favourite",
    "RecentlyExplored",
    "ChatSession",
    "ChatMessage",
    "Itinerary",
    "ItineraryStop",
    "Quiz",
    "QuizQuestion",
    "QuizAttempt",
    "CulturalArticle",
    "KnowledgeDocument",
    "KnowledgeChunk",
]
