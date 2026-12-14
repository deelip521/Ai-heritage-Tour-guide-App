"""Personalized AI Trip Itinerary and Stops models."""

from datetime import datetime, timezone
from sqlalchemy import DateTime, Float, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.session import Base


class Itinerary(Base):
    __tablename__ = "itineraries"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    title: Mapped[str] = mapped_column(String(220), nullable=False)
    destination_name: Mapped[str] = mapped_column(String(160), nullable=False)
    destination_id: Mapped[int | None] = mapped_column(
        ForeignKey("heritage_destinations.id", ondelete="SET NULL"), nullable=True
    )
    travel_date: Mapped[str | None] = mapped_column(String(40), nullable=True)
    num_days: Mapped[int] = mapped_column(Integer, default=2, nullable=False)
    available_hours_per_day: Mapped[float] = mapped_column(Float, default=7.0, nullable=False)
    budget: Mapped[str] = mapped_column(String(80), default="Moderate", nullable=False)
    num_travellers: Mapped[int] = mapped_column(Integer, default=2, nullable=False)
    interests: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    travel_pace: Mapped[str] = mapped_column(String(40), default="Balanced", nullable=False)
    overview: Mapped[str] = mapped_column(Text, default="", nullable=False)
    practical_tips: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    estimated_budget_breakdown: Mapped[str] = mapped_column(Text, default="", nullable=False)
    mode: Mapped[str] = mapped_column(String(30), default="demo", nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    user = relationship("User", back_populates="itineraries")
    stops = relationship(
        "ItineraryStop",
        back_populates="itinerary",
        cascade="all, delete-orphan",
        order_by="(ItineraryStop.day_number, ItineraryStop.stop_order)",
    )


class ItineraryStop(Base):
    __tablename__ = "itinerary_stops"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    itinerary_id: Mapped[int] = mapped_column(
        ForeignKey("itineraries.id", ondelete="CASCADE"), index=True, nullable=False
    )
    day_number: Mapped[int] = mapped_column(Integer, nullable=False)
    stop_order: Mapped[int] = mapped_column(Integer, nullable=False)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    destination_id: Mapped[int | None] = mapped_column(
        ForeignKey("heritage_destinations.id", ondelete="SET NULL"), nullable=True
    )
    duration_hours: Mapped[float] = mapped_column(Float, default=2.0, nullable=False)
    travel_distance_km: Mapped[float | None] = mapped_column(Float, nullable=True)
    time_slot: Mapped[str] = mapped_column(String(60), default="Morning", nullable=False)
    tips: Mapped[str] = mapped_column(Text, default="", nullable=False)

    itinerary = relationship("Itinerary", back_populates="stops")
