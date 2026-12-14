"""Heritage destination, image gallery, favourites, and recently explored models."""

from datetime import datetime, timezone
from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Integer, JSON, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.session import Base


class HeritageDestination(Base):
    __tablename__ = "heritage_destinations"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    slug: Mapped[str] = mapped_column(String(160), unique=True, index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(200), index=True, nullable=False)
    country: Mapped[str] = mapped_column(String(100), default="India", index=True, nullable=False)
    state: Mapped[str] = mapped_column(String(120), index=True, nullable=False)
    city: Mapped[str] = mapped_column(String(120), index=True, nullable=False)
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)
    category: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    historical_period: Mapped[str] = mapped_column(String(160), nullable=False)
    unesco_status: Mapped[str | None] = mapped_column(String(200), nullable=True)

    short_description: Mapped[str] = mapped_column(Text, nullable=False)
    detailed_history: Mapped[str] = mapped_column(Text, nullable=False)
    architecture: Mapped[str] = mapped_column(Text, nullable=False)
    cultural_significance: Mapped[str] = mapped_column(Text, nullable=False)

    interesting_facts: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    historical_timeline: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    important_events: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    visitor_info: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    suggested_duration_hours: Mapped[float] = mapped_column(Float, default=2.5, nullable=False)
    nearby_attractions: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    image_url: Mapped[str] = mapped_column(String(500), nullable=False)
    sources: Mapped[list] = mapped_column(JSON, default=list, nullable=False)

    is_featured: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    popularity_score: Mapped[int] = mapped_column(Integer, default=80, nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    images = relationship(
        "DestinationImage",
        back_populates="destination",
        cascade="all, delete-orphan",
        order_by="DestinationImage.display_order",
    )
    favourites = relationship("Favourite", back_populates="destination", cascade="all, delete-orphan")
    knowledge_documents = relationship("KnowledgeDocument", back_populates="destination")


class DestinationImage(Base):
    __tablename__ = "destination_images"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    destination_id: Mapped[int] = mapped_column(
        ForeignKey("heritage_destinations.id", ondelete="CASCADE"), index=True, nullable=False
    )
    image_url: Mapped[str] = mapped_column(String(500), nullable=False)
    caption: Mapped[str] = mapped_column(String(255), default="", nullable=False)
    attribution: Mapped[str] = mapped_column(String(255), default="", nullable=False)
    display_order: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    destination = relationship("HeritageDestination", back_populates="images")


class Favourite(Base):
    __tablename__ = "favourites"
    __table_args__ = (UniqueConstraint("user_id", "destination_id", name="uq_user_dest_favourite"),)

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    destination_id: Mapped[int] = mapped_column(
        ForeignKey("heritage_destinations.id", ondelete="CASCADE"), index=True, nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    user = relationship("User", back_populates="favourites")
    destination = relationship("HeritageDestination", back_populates="favourites")


class RecentlyExplored(Base):
    __tablename__ = "recently_explored"
    __table_args__ = (UniqueConstraint("user_id", "destination_id", name="uq_user_dest_recent"),)

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    destination_id: Mapped[int] = mapped_column(
        ForeignKey("heritage_destinations.id", ondelete="CASCADE"), index=True, nullable=False
    )
    viewed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    user = relationship("User", back_populates="recently_explored")
    destination = relationship("HeritageDestination")
