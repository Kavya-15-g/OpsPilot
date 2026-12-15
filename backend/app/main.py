from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text
from prometheus_client import make_asgi_app, Counter

from app.database import engine, Base
from app.models.service import Service
from app.api.services import router as services_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create database tables when the application starts.
    Base.metadata.create_all(bind=engine)
    yield
    # Add shutdown cleanup here if needed in the future.


app = FastAPI(
    title="OpsPilot API",
    description="Application and Incident Management Platform",
    version="1.0.0",
    lifespan=lifespan
)


REQUEST_COUNT = Counter(
    "opspilot_api_requests_total",
    "Total number of API requests"
)


@app.middleware("http")
async def count_requests(request, call_next):
    REQUEST_COUNT.inc()
    response = await call_next(request)
    return response


@app.get("/")
def home():
    return {
        "message": "Welcome to OpsPilot",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": "OpsPilot"
    }


@app.get("/health/database")
def database_health():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {
        "status": "healthy",
        "database": "PostgreSQL"
    }


app.include_router(
    services_router,
    prefix="/api/v1/services",
    tags=["Services"]
)

metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)
