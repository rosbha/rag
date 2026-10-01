from fastapi import APIRouter

healthrouter = APIRouter()



@healthrouter.get("/")
async def health_check():
    return {"status": "working"}
