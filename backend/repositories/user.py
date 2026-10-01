from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from database.models import User

async def get_by_email(db: AsyncSession, identifier: str) -> User | None:
    cleaned = identifier.strip().lower()
    return await db.scalar(
        select(User).where(
            (User.email == cleaned) | (User.full_name.ilike(identifier.strip()))
        )
    )

async def get_by_id(db: AsyncSession, user_id) -> User | None:
    return await db.get(User, user_id)

async def create(db: AsyncSession, *, email: str, hashed_password: str, full_name: str | None) -> User:
    user = User(email=email.lower(), hashed_password=hashed_password, full_name=full_name)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user