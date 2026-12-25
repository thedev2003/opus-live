# backend/app/models/payment.py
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
)
from sqlmodel import Field, SQLModel


class Payment(SQLModel, table=True):
    __tablename__ = "payments"
    __table_args__ = (
        CheckConstraint("amount_paise >= 0", name="ck_payments_amount_paise"),
        CheckConstraint(
            "status IN ('SUCCEEDED', 'FAILED', 'REFUNDED')",
            name="ck_payments_status",
        ),
        Index("ix_payments_booking", "booking_id"),
    )

    id: int | None = Field(
        default=None,
        sa_column=Column(Integer, Identity(always=True), primary_key=True),
    )
    booking_id: int = Field(
        sa_column=Column(Integer, ForeignKey("bookings.id", ondelete="RESTRICT"), nullable=False),
    )
    idempotency_key: str = Field(sa_column=Column(Text, nullable=False, unique=True))
    amount_paise: int = Field(sa_column=Column(Integer, nullable=False))
    status: str = Field(sa_column=Column(Text, nullable=False))
    provider_ref: str | None = Field(default=None, sa_column=Column(Text, nullable=True))
    created_at: datetime | None = Field(
        default=None,
        sa_column=Column(DateTime(timezone=True), nullable=False, server_default=func.now()),
    )