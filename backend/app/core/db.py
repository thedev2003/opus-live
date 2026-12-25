# backend/app/core/db.py
from collections.abc import Generator
from datetime import datetime

from sqlalchemy import func
from sqlmodel import select, Session, create_engine, SQLModel

from app.core.config import settings

engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=5,
)

# A func with "yield" is a generator func.
# Such func returns a generator object.


def get_session() -> Generator[Session, None, None]:
    """Provide one isolated database session per HTTP request."""
    with Session(engine, expire_on_commit=False) as session:
        yield session


def db_now(session: Session) -> datetime:
    """Return the live PostgreSQL clock for expiry and event-start checks (INV-5)."""
    return session.exec(select(func.clock_timestamp())).one()


def create_db_and_tables() -> None:
    """TEMPORARY helper until Alembic is added (replaces `alembic upgrade head`)."""
    # this is lazy import
    # Without line below, SQLModel.metadata is empty and the next line creates 0 tables.
    import app.models  # noqa: F401, PLC0415  # Registers all 7 models in SQLModel.metadata

    SQLModel.metadata.create_all(engine) # Reads every table in that metadata catalog, sorts them in parent-before-child order

	
# F401 warns about an "imported but unused" module (the linter cannot see that importing it has the side effect of filling SQLModel.metadata)

# PLC0415 warns about an import placed outside the top of a file