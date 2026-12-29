
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.config import settings
from app.routers import health, employees, policies, holidays


logging.basicConfig(
    level=getattr(logging, settings.log_level.upper(), logging.INFO),
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger("evabot-api")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(
        "Starting %s in %s mode",
        settings.app_name,
        settings.environment
    )
    yield
    logger.info("Shutting down %s", settings.app_name)


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="Employee Profile and Policy API backed by PostgreSQL.",
    lifespan=lifespan,
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(
        "Request started: %s %s",
        request.method,
        request.url.path
    )

    response = await call_next(request)

    logger.info(
        "Request completed: %s %s - %s",
        request.method,
        request.url.path,
        response.status_code
    )

    return response


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.exception(
        "Unhandled error on %s %s",
        request.method,
        request.url.path
    )

    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error",
            "path": request.url.path
        }
    )


# Health endpoint remains available without version prefix.
app.include_router(health.router)

# Version 1 new updated API endpoints.
app.include_router(employees.router, prefix="/api/v1")
app.include_router(policies.router, prefix="/api/v1")
app.include_router(holidays.router, prefix="/api/v1")
app.include_router(employees.legacy_router)