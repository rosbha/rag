from fastapi import APIRouter
from .chat import chatrouter as chat_router
from .documents import documentsrouter as documents_router
from .healthcheck import healthrouter as healthcheck_router
from .auth import authrouter
router = APIRouter()

router.include_router(healthcheck_router, prefix="/healthcheck", tags=["Healthcheck"])
router.include_router(chat_router, prefix="/chat", tags=["Chat"])
router.include_router(documents_router, prefix="/documents", tags=["Documents"])
router.include_router(authrouter, prefix="/auth", tags=["Auth"])

