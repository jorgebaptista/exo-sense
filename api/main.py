"""ExoSense API - FastAPI backend for exoplanet detection."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import analyze, health, report

app = FastAPI(
    title="ExoSense API",
    description="FastAPI backend for exoplanet detection and analysis",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router)
app.include_router(analyze.router)
app.include_router(report.router)


@app.get("/healthz")
async def health_check() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "ok"}


@app.get("/")
async def root() -> dict[str, str]:
    """Root endpoint."""
    return {"message": "ExoSense API - Ready for development!"}
