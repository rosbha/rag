from fastapi import FastAPI
from config.settings import PROJECT_NAME, PROJECT_DESCRIPTION, PROJECT_VERSION
from api.routes.routes import router
from prometheus_fastapi_instrumentator import Instrumentator


app = FastAPI(title=PROJECT_NAME, description=PROJECT_DESCRIPTION, version=PROJECT_VERSION)


Instrumentator(should_group_status_codes=True,should_ignore_untemplated=True,excluded_handlers=["/metrics", "/health"]).instrument(app).expose(app, endpoint="/metrics", include_in_schema=False)

app.include_router(router, prefix="/api/v1")

