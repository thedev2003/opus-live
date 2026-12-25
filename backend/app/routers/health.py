# backend/app/routers/health.py
from typing import Annotated

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy import text
from sqlmodel import Session

from app.core.db import get_session

router = APIRouter(tags=["health"])


class HealthOut(BaseModel):
    status: str


@router.get("/health", response_model=HealthOut)
def health_check(session: Annotated[Session, Depends(get_session)]) -> HealthOut:
    session.exec(text("SELECT 1"))
    return HealthOut(status="ok")