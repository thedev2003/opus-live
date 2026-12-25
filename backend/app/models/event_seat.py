# backend/app/models/event_seat.py
from sqlalchemy import (
    CheckConstraint,
    Column,
    ForeignKey,
    Identity,
    Index,
    Integer,
    Text,
    UniqueConstraint,
    text,
)
from sqlmodel import Field, SQLModel

from app.core.constants import SEAT_AVAILABLE


class EventSeat(SQLModel, table=True):
    __tablename__ = "event_seats"
    __table_args__ = (
        CheckConstraint(
            "status IN ('AVAILABLE', 'HELD', 'BOOKED')",
            name="ck_event_seats_status",
        ),
        UniqueConstraint(
            "event_id", "row_label", "seat_number", name="uq_event_seats_position"
        ),
        Index("ix_event_seats_event_status", "event_id", "status"),
        Index("ix_event_seats_section", "section_id"),
    )

    id: int | None = Field(
        default=None,
        sa_column=Column(Integer, Identity(always=True), primary_key=True),
    )
    event_id: int = Field(
        sa_column=Column(Integer, ForeignKey("events.id", ondelete="CASCADE"), nullable=False),
    )
    section_id: int = Field(
        sa_column=Column(
            Integer, ForeignKey("seat_sections.id", ondelete="CASCADE"), nullable=False
        ),
    )
    row_label: str = Field(sa_column=Column(Text, nullable=False))
    seat_number: int = Field(sa_column=Column(Integer, nullable=False))
    status: str = Field(
        default=SEAT_AVAILABLE,
        sa_column=Column(Text, nullable=False, server_default=text("'AVAILABLE'")),
    )