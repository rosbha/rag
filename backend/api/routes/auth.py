from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.exc import IntegrityError
from api.dependencies import CurrentUser, DbSession
from core.security import DUMMY_HASHED_PASSWORD, create_access_token, hash_password, verify_password
from repositories import user as user_repo
from schemas.user import Token, UserCreate, UserOut

authrouter = APIRouter()

@authrouter.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
async def register(payload: UserCreate, db: DbSession):
    if await user_repo.get_by_email(db, payload.email):
        raise HTTPException(status.HTTP_409_CONFLICT, "Email already registered")
    try:
        return await user_repo.create(db,email=payload.email,hashed_password=hash_password(payload.password),full_name=payload.full_name)
    except IntegrityError:         
        await db.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, "Email already registered")



@authrouter.post("/login", response_model=Token)
async def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], db: DbSession):
    user = await user_repo.get_by_email(db, form.username)   

    # Always run a hash verification so response time doesn't reveal if the email exists
    hashed = user.hashed_password if user else DUMMY_HASHED_PASSWORD
    valid = verify_password(form.password, hashed)

    if not user or not valid or not user.is_active:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED,"Incorrect email or password",headers={"WWW-Authenticate": "Bearer"})
    return Token(access_token=create_access_token(str(user.id)))

@authrouter.get("/me", response_model=UserOut)
async def read_me(current_user: CurrentUser):
    return current_user