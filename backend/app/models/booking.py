# backend/app/models/booking.py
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

from app.core.constants import BOOKING_PENDING


class Booking(SQLModel, table=True):
    __tablename__ = "bookings"
    __table_args__ = (
        CheckConstraint(
            "status IN ('PENDING', 'CONFIRMED', 'EXPIRED', 'CANCELLED')",
            name="ck_bookings_status",
        ),
        CheckConstraint("total_paise >= 0", name="ck_bookings_total_paise"),
        Index("ix_bookings_user_created", "user_id", text("created_at DESC")),
        Index("ix_bookings_status_expires", "status", "expires_at"),
        Index("ix_bookings_event", "event_id"),
    )

    id: int | None = Field(
        default=None,
        sa_column=Column(Integer, Identity(always=True), primary_key=True),
    )
    reference: str = Field(sa_column=Column(Text, nullable=False, unique=True))
    user_id: int = Field(
        sa_column=Column(Integer, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False),
    )
    event_id: int = Field(
        sa_column=Column(Integer, ForeignKey("events.id", ondelete="RESTRICT"), nullable=False),
    )
    status: str = Field(
        default=BOOKING_PENDING,
        sa_column=Column(Text, nullable=False, server_default=text("'PENDING'")),
    )
    total_paise: int = Field(sa_column=Column(Integer, nullable=False))
    expires_at: datetime = Field(sa_column=Column(DateTime(timezone=True), nullable=False))
    created_at: datetime | None = Field(
        default=None,
        sa_column=Column(DateTime(timezone=True), nullable=False, server_default=func.now()),
    )
    confirmed_at: datetime | None = Field(
        default=None,
        sa_column=Column(DateTime(timezone=True), nullable=True),
    )
    cancelled_at: datetime | None = Field(
        default=None,
        sa_column=Column(DateTime(timezone=True), nullable=True),
    )