# backend/app/models/event.py
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    Column,
    DateTime,
    ForeignKey,
    Identity,
    Index,
    Integer,
    Text,
    func,
    text,
)
from sqlmodel import Field, SQLModel

from app.core.constants import EVENT_DRAFT


class Event(SQLModel, table=True):
    __tablename__ = "events"
    __table_args__ = (
        CheckConstraint(
            "category IN ('concert', 'theatre', 'sports', 'comedy', 'workshop')",
            name="ck_events_category",
        ),
        CheckConstraint("status IN ('DRAFT', 'PUBLISHED')", name="ck_events_status"),
        Index("ix_events_status_starts", "status", "starts_at"),
        Index("ix_events_city", "city"),
        Index("ix_events_category", "category"),
    )

    id: int | None = Field(
        default=None,
        sa_column=Column(Integer, Identity(always=True), primary_key=True),
    )
    title: str = Field(sa_column=Column(Text, nullable=False))
    description: str = Field(
        default="",
        sa_column=Column(Text, nullable=False, server_default=text("''")),
    )
    category: str = Field(sa_column=Column(Text, nullable=False))
    venue_name: str = Field(sa_column=Column(Text, nullable=False))
    city: str = Field(sa_column=Column(Text, nullable=False))
    starts_at: datetime = Field(sa_column=Column(DateTime(timezone=True), nullable=False))
    cover_image_url: str | None = Field(default=None, sa_column=Column(Text, nullable=True))
    status: str = Field(
        default=EVENT_DRAFT,
        sa_column=Column(Text, nullable=False, server_default=text("'DRAFT'")),
    )
    created_by: int = Field(
        sa_column=Column(Integer, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False),
    )
    created_at: datetime | None = Field(
        default=None,
        sa_column=Column(DateTime(timezone=True), nullable=False, server_default=func.now()),
    )