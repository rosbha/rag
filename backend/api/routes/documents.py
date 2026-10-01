from fastapi import APIRouter

from api.dependencies import CurrentUser

documentsrouter = APIRouter()



@documentsrouter.post("/upload")
async def upload_document(current_user: CurrentUser):
    return {"status": "working"}


@documentsrouter.get("/")
async def list_documents(current_user: CurrentUser):
    return {"status": "working"}


@documentsrouter.delete("/{document_id}")
async def delete_document(document_id: str, current_user: CurrentUser):
    return {"status": "working"}

