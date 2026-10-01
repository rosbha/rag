from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from database.models import User

async def get_by_email(db: AsyncSession, email: str) -> User | None:
    return await db.scalar(select(User).where(User.email == email.lower()))

async def get_by_id(db: AsyncSession, user_id) -> User | None:
    return await db.get(User, user_id)

async def create(db: AsyncSession, *, email: str, hashed_password: str, full_name: str | None) -> User:
    user = User(email=email.lower(), hashed_password=hashed_password, full_name=full_name)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user