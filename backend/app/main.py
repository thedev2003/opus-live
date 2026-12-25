# backend/app/main.py
from fastapi import FastAPI

from app.routers import health

# Future chunks plug in right here:
# from app.core.errors import register_exception_handlers   # Chunk 3
# from app.routers import auth                              # Chunk 4
# from app.routers import admin                             # Chunk 5
# from app.routers import events                            # Chunk 6
# from app.routers import bookings                          # Chunk 7

API_V1_PREFIX = "/api/v1"

app = FastAPI(
    title="OpusLive API",
    version="1.0.0",
)

# register_exception_handlers(app)                          # Chunk 3

app.include_router(health.router, prefix=API_V1_PREFIX)
# app.include_router(admin.router, prefix=API_V1_PREFIX)    # Chunk 5
# app.include_router(events.router, prefix=API_V1_PREFIX)   # Chunk 6
# app.include_router(bookings.router, prefix=API_V1_PREFIX) # Chunk 7