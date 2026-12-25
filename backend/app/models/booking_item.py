# backend/app/models/booking_item.py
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
    UniqueConstraint,
    text,
)
from sqlmodel import Field, SQLModel


class BookingItem(SQLModel, table=True):
    __tablename__ = "booking_items"
    __table_args__ = (
        CheckConstraint("price_paise > 0", name="ck_booking_items_price_paise"),
        UniqueConstraint("booking_id", "event_seat_id", name="uq_booking_items_booking_seat"),
        Index("ix_booking_items_booking", "booking_id"),
        # Safety net (INV-1): at most one LIVE item per seat at any moment
        Index(
            "ux_booking_items_live_seat",
            "event_seat_id",
            unique=True,
            postgresql_where=text("released_at IS NULL"),
        ),
    )

    id: int | None = Field(
        default=None,
        sa_column=Column(Integer, Identity(always=True), primary_key=True),
    )
    booking_id: int = Field(
        sa_column=Column(Integer, ForeignKey("bookings.id", ondelete="CASCADE"), nullable=False),
    )
    event_seat_id: int = Field(
        sa_column=Column(
            Integer, ForeignKey("event_seats.id", ondelete="RESTRICT"), nullable=False
        ),
    )
    price_paise: int = Field(sa_column=Column(Integer, nullable=False))
    ticket_code: str | None = Field(
        default=None,
        sa_column=Column(Text, nullable=True, unique=True),
    )
    released_at: datetime | None = Field(
        default=None,
        sa_column=Column(DateTime(timezone=True), nullable=True),
    )