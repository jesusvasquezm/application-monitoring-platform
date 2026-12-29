from fastapi import FastAPI
from app.api.routes.health import router as health_router

app = FastAPI(
    title="Application Monitoring Platform",
    description="API for monitoring applications and managing incidents.",
    version="1.0.0"
)

app.include_router(health_router)