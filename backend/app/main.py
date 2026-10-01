from fastapi import FastAPI
from config.settings import PROJECT_NAME, PROJECT_DESCRIPTION, PROJECT_VERSION
from api.routes.routes import router

app = FastAPI(title=PROJECT_NAME, description=PROJECT_DESCRIPTION, version=PROJECT_VERSION)

app.include_router(router, prefix="/api/v1")

