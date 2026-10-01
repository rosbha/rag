from typing import Annotated 
from typing import Annotated
from uuid import UUID
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from core.security import decode_access_token
from database.database import get_db
from database.models import User
from repositories import user as user_repo

from core.metrics import AUTH_REQUESTS_TOTAL

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

DbSession = Annotated[AsyncSession, Depends(get_db)]

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], db: DbSession) -> User:
    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = decode_access_token(token)
        user_id = UUID(payload["sub"])
    except (jwt.InvalidTokenError, KeyError, ValueError):
        AUTH_REQUESTS_TOTAL.labels(endpoint="token_auth", status="invalid_token").inc()
        raise credentials_error

    user = await user_repo.get_by_id(db, user_id)
    if user is None or not user.is_active:
        AUTH_REQUESTS_TOTAL.labels(endpoint="token_auth", status="user_not_found_or_inactive").inc()
        raise credentials_error
    return user

CurrentUser = Annotated[User, Depends(get_current_user)]