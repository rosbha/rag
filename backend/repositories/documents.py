from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database.models import Document
from schemas.document import DocumentCreate, DocumentUpdate


async def get_by_id(db: AsyncSession, document_id: UUID, user_id: UUID) -> Document | None:
    """Fetch a document only if it belongs to user_id."""
    result = await db.execute(select(Document).where(Document.id == document_id, Document.user_id == user_id))
    return result.scalar_one_or_none()


async def list_by_user(db: AsyncSession, user_id: UUID, limit: int = 50, offset: int = 0) -> list[Document]:
    result = await db.execute(select(Document).where(Document.user_id == user_id).order_by(Document.created_at.desc()).limit(limit).offset(offset))
    return list(result.scalars().all())


async def create(db: AsyncSession,document_data: DocumentCreate,user_id: UUID,file_path: str) -> Document:
    """file_path must be generated server-side (e.g. f"{user_id}/{uuid4()}.pdf")."""
    document = Document(user_id=user_id, file_path=file_path, **document_data.model_dump())
    db.add(document)
    await db.commit()
    await db.refresh(document)
    return document


async def update(db: AsyncSession,document_id: UUID,user_id: UUID,document_data: DocumentUpdate) -> Document | None:
    document = await get_by_id(db, document_id, user_id)
    if not document:
        return None
    changes = document_data.model_dump(exclude_unset=True, exclude_none=True)
    for field, value in changes.items():
        setattr(document, field, value)

    await db.commit()
    await db.refresh(document)
    return document


async def delete(db: AsyncSession, document_id: UUID, user_id: UUID) -> bool:
    document = await get_by_id(db, document_id, user_id)
    if not document:
        return False
    await db.delete(document)
    await db.commit()
    return True