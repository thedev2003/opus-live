# backend/app/schemas/common.py
from typing import Any, Generic, TypeVar

from pydantic import BaseModel, Field

# placeholder for real schema later
T = TypeVar("T")


class Page(BaseModel, Generic[T]):
    items: list[T]
    total: int
    page: int
    page_size: int


class ErrorDetail(BaseModel):
    code: str
    message: str
    details: dict[str, Any] = Field(default_factory=dict)


class ErrorOut(BaseModel):
    error: ErrorDetail