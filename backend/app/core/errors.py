# backend/app/core/errors.py
from typing import Any

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

class ErrorCode:
    # 401
    UNAUTHENTICATED = "UNAUTHENTICATED"
    INVALID_CREDENTIALS = "INVALID_CREDENTIALS"
    
    # 402
    PAYMENT_FAILED = "PAYMENT_FAILED"
    
    # 403
    FORBIDDEN = "FORBIDDEN"
    
    # 404
    NOT_FOUND = "NOT_FOUND"
    
    # 405 (router verb mismatch)
    METHOD_NOT_ALLOWED = "METHOD_NOT_ALLOWED"
    
    # 409
    EMAIL_TAKEN = "EMAIL_TAKEN"
    SEATS_UNAVAILABLE = "SEATS_UNAVAILABLE"
    EVENT_NOT_PUBLISHED = "EVENT_NOT_PUBLISHED"
    EVENT_ALREADY_STARTED = "EVENT_ALREADY_STARTED"
    EVENT_ALREADY_PUBLISHED = "EVENT_ALREADY_PUBLISHED"
    HOLD_EXPIRED = "HOLD_EXPIRED"
    BOOKING_NOT_PENDING = "BOOKING_NOT_PENDING"
    BOOKING_NOT_CANCELLABLE = "BOOKING_NOT_CANCELLABLE"
    IDEMPOTENCY_KEY_REUSED = "IDEMPOTENCY_KEY_REUSED"
    TICKET_NOT_AVAILABLE = "TICKET_NOT_AVAILABLE"
    
    # 422
    VALIDATION_ERROR = "VALIDATION_ERROR"
    TOO_MANY_SEATS = "TOO_MANY_SEATS"
    
    # Fallback
    HTTP_ERROR = "HTTP_ERROR"


_STATUS_TO_CODE: dict[int, str] = {
    401: ErrorCode.UNAUTHENTICATED,
    403: ErrorCode.FORBIDDEN,
    404: ErrorCode.NOT_FOUND,
    405: ErrorCode.METHOD_NOT_ALLOWED,
}

_LOC_PREFIXES = {"body", "query", "path", "header", "cookie"}


# AppError can be raised anywhere within the app
class AppError(Exception):
    """Domain error raised by services and rendered in the INV-8 envelope."""

    def __init__(self,
        status: int,
        code: str,
        message: str,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message
        self.details = details if details is not None else {}


def _error_response(
    status: int,
    code: str,
    message: str,
    details: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
) -> JSONResponse:
    return JSONResponse(
        status_code=status,
        content={
            "error": {
                "code": code,
                "message": message,
                "details": details if details is not None else {},
            }
        },
        headers=headers,
    )



# handler for errors in request validation
def _format_field_loc(loc: tuple[Any, ...]) -> str:
    parts = [str(p) for p in loc]
    if parts and parts[0] in _LOC_PREFIXES:
        parts = parts[1:]
    return ".".join(parts) or "request"



# Exception handler for the backend app with 3 types of errors
def register_exception_handlers(app: FastAPI) -> None:

	# 1. errors during business logic, like seat taken, seat unavailable, etc.
    @app.exception_handler(AppError)
    async def handle_app_error(_req: Request, exc: AppError) -> JSONResponse:
        return _error_response(exc.status, exc.code, exc.message, exc.details)



	# 2. errors in routing strings and HTTP verbs, invalid paths, etc.
    @app.exception_handler(StarletteHTTPException)
    async def handle_http_exception(_req: Request, exc: StarletteHTTPException) -> JSONResponse:
        code = _STATUS_TO_CODE.get(exc.status_code, ErrorCode.HTTP_ERROR)
        message = exc.detail if isinstance(exc.detail, str) else "Request failed."
        return _error_response(exc.status_code, code, message, headers=exc.headers)



	# 3. errors during request validation, like missing fields, invalid types, etc.
    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(_req: Request, exc: RequestValidationError) -> JSONResponse:
        fields = [
            {"field": _format_field_loc(err["loc"]), "message": err["msg"]} for err in exc.errors()
        ]
        return _error_response(
            422,
            ErrorCode.VALIDATION_ERROR,
            "Invalid request data.",
            {"fields": fields},
        )