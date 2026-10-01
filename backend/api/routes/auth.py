from fastapi import APIRouter, HTTPException, status

from sqlalchemy.exc import IntegrityError
from api.dependencies import CurrentUser, DbSession
from core.security import DUMMY_HASHED_PASSWORD, create_access_token, hash_password, verify_password
from core.metrics import AUTH_LATENCY_SECONDS, AUTH_REQUESTS_TOTAL
from repositories import user as user_repo
from schemas.user import Token, UserCreate, UserLogin, UserOut

authrouter = APIRouter()

@authrouter.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
async def register(payload: UserCreate, db: DbSession):
    with AUTH_LATENCY_SECONDS.labels(endpoint="register").time():
        if await user_repo.get_by_email(db, payload.email):
            AUTH_REQUESTS_TOTAL.labels(endpoint="register", status="conflict").inc()
            raise HTTPException(status.HTTP_409_CONFLICT, "Email already registered")
        try:
            user = await user_repo.create(db, email=payload.email, hashed_password=hash_password(payload.password), full_name=payload.full_name)
            AUTH_REQUESTS_TOTAL.labels(endpoint="register", status="success").inc()
            return user
        except IntegrityError:         
            await db.rollback()
            AUTH_REQUESTS_TOTAL.labels(endpoint="register", status="conflict").inc()
            raise HTTPException(status.HTTP_409_CONFLICT, "Email already registered")
        except Exception:
            AUTH_REQUESTS_TOTAL.labels(endpoint="register", status="error").inc()
            raise


import logging

logger = logging.getLogger(__name__)

async def _authenticate_user(identifier: str, password: str, db: DbSession) -> Token:
    cleaned = identifier.strip()
    user = await user_repo.get_by_email(db, cleaned)

    # Constant-time dummy verify if user doesn't exist
    hashed = user.hashed_password if user else DUMMY_HASHED_PASSWORD
    valid = verify_password(password, hashed)

    if not user:
        logger.warning("Auth failure: No user found for identifier '%s'", cleaned)
        AUTH_REQUESTS_TOTAL.labels(endpoint="login", status="failed").inc()
        raise HTTPException(
            status.HTTP_401_UNAUTHORIZED,
            "Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not valid:
        logger.warning("Auth failure: Invalid password for user '%s'", user.email)
        AUTH_REQUESTS_TOTAL.labels(endpoint="login", status="failed").inc()
        raise HTTPException(
            status.HTTP_401_UNAUTHORIZED,
            "Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not user.is_active:
        logger.warning("Auth failure: User account '%s' is inactive", user.email)
        AUTH_REQUESTS_TOTAL.labels(endpoint="login", status="failed").inc()
        raise HTTPException(
            status.HTTP_401_UNAUTHORIZED,
            "Account is inactive",
            headers={"WWW-Authenticate": "Bearer"},
        )

    AUTH_REQUESTS_TOTAL.labels(endpoint="login", status="success").inc()
    return Token(access_token=create_access_token(str(user.id)))


@authrouter.post("/login", response_model=Token)
async def login(payload: UserLogin, db: DbSession):
    with AUTH_LATENCY_SECONDS.labels(endpoint="login").time():
        return await _authenticate_user(payload.email, payload.password, db)



@authrouter.get("/me", response_model=UserOut)
async def read_me(current_user: CurrentUser):
    with AUTH_LATENCY_SECONDS.labels(endpoint="me").time():
        AUTH_REQUESTS_TOTAL.labels(endpoint="me", status="success").inc()
        return current_user