from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class DocumentCreate(BaseModel):
    """Client input. file_path is intentionally NOT here: the server generates it."""
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    file_type: str = Field(min_length=1, max_length=50, description="Type of the document file")
    name: str = Field(min_length=1, max_length=255, description="Name of the document")


class DocumentUpdate(BaseModel):
    """Partial update. file_path is not client-editable."""
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    file_type: str | None = Field(default=None, min_length=1, max_length=50, description="Updated type of the document file")
    name: str | None = Field(default=None, min_length=1, max_length=255, description="Updated name of the document")


class DocumentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    user_id: UUID
    file_type: str
    file_path: str
    name: str
    created_at: datetime
    updated_at: datetime