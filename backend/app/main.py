from collections.abc import AsyncGenerator              
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.db import create_db_and_tables
from app.routers import health
from app.core.errors import register_exception_handlers   	# Chunk 3
# from app.routers import auth                              # Chunk 4
# from app.routers import admin                             # Chunk 5
# from app.routers import events                            # Chunk 6
# from app.routers import bookings                          # Chunk 7

API_V1_PREFIX = "/api/v1"

# Without the decorator, async def plus yield produces an ASYNC GENERATOR, 
# not the ASYNC CONTEXT MANAGER that FastAPI expects.
@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator[None, None]:
	"""Lifespan context manager for FastAPI app."""
	print("Starting up...")
	create_db_and_tables()
	print("API is ready!")

	try:
		yield

	finally:
		print("Shutting down...")


app = FastAPI(
    title="OpusLive API",
    version="1.0.0",
    lifespan=lifespan,
)

register_exception_handlers(app)                          	# Chunk 3
# adds AppError, StarletteHTTPException, and RequestValidationError into 
# app.exception_handlers (overriding FastAPI's built-in defaults for the last two).



app.include_router(health.router, prefix=API_V1_PREFIX)
# app.include_router(admin.router, prefix=API_V1_PREFIX)    # Chunk 5
# app.include_router(events.router, prefix=API_V1_PREFIX)   # Chunk 6
# app.include_router(bookings.router, prefix=API_V1_PREFIX) # Chunk 7