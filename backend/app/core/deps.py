# backend/app/core/deps.py
from typing import Annotated

import jwt
from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlmodel import Session

from app.core.constants import ROLE_ADMIN
from app.core.db import get_session
from app.core.errors import AppError, ErrorCode
from app.core.security import decode_token
from app.models.user import User

bearer_scheme = HTTPBearer(auto_error=False)
# restrict FASTapi from raising its own error, only raise AppError


SessionDep = Annotated[Session, Depends(get_session)]
BearerCreds = Annotated[HTTPAuthorizationCredentials | None, Depends(bearer_scheme)]


def get_current_user(session: SessionDep, creds: BearerCreds) -> User:
    if creds is None or creds.scheme.lower() != "bearer" or not creds.credentials:
        raise AppError(401, ErrorCode.UNAUTHENTICATED, "Authentication required.")
	
    try:
        payload = decode_token(creds.credentials)
        user_id = int(payload["sub"])
    except (jwt.PyJWTError, KeyError, TypeError, ValueError) as exc:
        raise AppError(401, ErrorCode.UNAUTHENTICATED, "Invalid or expired token.") from exc

    # Load from DB on every request so role/account changes take effect immediately
    user = session.get(User, user_id)
    if user is None:
        raise AppError(401, ErrorCode.UNAUTHENTICATED, "User not found.")

    return user

CurrentUser = Annotated[User, Depends(get_current_user)]


def require_admin(user: CurrentUser) -> User:
    if user.role != ROLE_ADMIN:
        raise AppError(403, ErrorCode.FORBIDDEN, "Admin access required.")
    return user

AdminUser = Annotated[User, Depends(require_admin)]

# Chunk 6 will add `expire_stale_holds(session: SessionDep)` here once hold_expiry.py exists.