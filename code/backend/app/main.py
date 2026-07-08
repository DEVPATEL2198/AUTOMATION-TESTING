from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import auth, builds, health, organizations, test_runs
from app.core.config import settings
from app.db.session import create_schema


@asynccontextmanager
async def lifespan(_: FastAPI):
    if settings.auto_create_schema:
        create_schema()
    yield


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(health.router)
app.include_router(auth.router, prefix=settings.api_prefix)
app.include_router(organizations.router, prefix=settings.api_prefix)
app.include_router(builds.router, prefix=settings.api_prefix)
app.include_router(test_runs.router, prefix=settings.api_prefix)
