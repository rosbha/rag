from fastapi import APIRouter
from api.dependencies import CurrentUser, DbSession

chatrouter = APIRouter()




@chatrouter.post("/message")
async def chat(payload: dict, current_user: CurrentUser):
    return {"status": "working"}


@chatrouter.get("/history")
async def chat_history(payload:dict , current_user: CurrentUser):
    return {"status": "working"}

