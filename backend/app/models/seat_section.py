# backend/app/models/seat_section.py
from sqlalchemy import (
    CheckConstraint,
    Column,
    ForeignKey,
    Identity,
    Integer,
    Text,
    UniqueConstraint,
    text,
)
from sqlmodel import Field, SQLModel


class SeatSection(SQLModel, table=True):
    __tablename__ = "seat_sections"
    __table_args__ = (
        CheckConstraint("price_paise > 0", name="ck_seat_sections_price_paise"),
        CheckConstraint("rows_count BETWEEN 1 AND 26", name="ck_seat_sections_rows_count"),
        CheckConstraint("seats_per_row BETWEEN 1 AND 40", name="ck_seat_sections_seats_per_row"),
        UniqueConstraint("event_id", "name", name="uq_seat_sections_event_name"),
    )

    id: int | None = Field(
        default=None,
        sa_column=Column(Integer, Identity(always=True), primary_key=True),
    )
    event_id: int = Field(
        sa_column=Column(Integer, ForeignKey("events.id", ondelete="CASCADE"), nullable=False),
    )
    name: str = Field(sa_column=Column(Text, nullable=False))
    price_paise: int = Field(sa_column=Column(Integer, nullable=False))
    color: str = Field(
        default="#3182CE",
        sa_column=Column(Text, nullable=False, server_default=text("'#3182CE'")),
    )
    sort_order: int = Field(sa_column=Column(Integer, nullable=False))
    rows_count: int = Field(sa_column=Column(Integer, nullable=False))
    seats_per_row: int = Field(sa_column=Column(Integer, nullable=False))