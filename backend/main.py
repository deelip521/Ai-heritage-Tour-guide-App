"""Heritage Guide FastAPI application entry point."""

import os
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api import admin, ai, auth, culture, destinations, favourites, maps, quizzes, users
from app.core.config import get_settings
from app.database.init_db import init_database

settings = get_settings()
DEFAULT_FRONTEND_DIST = Path(__file__).resolve().parent.parent / "frontend" / "dist"
FRONTEND_DIST = Path(os.getenv("FRONTEND_DIST", str(DEFAULT_FRONTEND_DIST))).resolve()
SERVE_FRONTEND = (
    os.getenv("SERVE_FRONTEND", "true").lower() == "true"
    and (FRONTEND_DIST / "index.html").is_file()
)


@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_database(seed_if_empty=True)
    yield


app = FastAPI(
    title="Heritage Guide API",
    description=(
        "AI-Powered Heritage Tourism Platform REST API featuring grounded Gemini RAG historical guidance, "
        "personalized trip planning, interactive OpenStreetMap geospatial discovery, cultural articles, quizzes, and admin curation."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(destinations.router)
app.include_router(favourites.router)
app.include_router(ai.router)
app.include_router(maps.router)
app.include_router(culture.router)
app.include_router(quizzes.router)
app.include_router(admin.router)


@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok"}


@app.get("/api/info", tags=["Health"])
def api_info():
    return {
        "name": settings.APP_NAME,
        "status": "operational",
        "docs": "/docs",
        "gemini_configured": settings.gemini_configured,
    }


if SERVE_FRONTEND:
    if (FRONTEND_DIST / "assets").is_dir():
        app.mount("/assets", StaticFiles(directory=FRONTEND_DIST / "assets"), name="assets")
    if (FRONTEND_DIST / "images").is_dir():
        app.mount("/images", StaticFiles(directory=FRONTEND_DIST / "images"), name="images")

    @app.get("/{full_path:path}", include_in_schema=False)
    def serve_spa(full_path: str):
        if full_path.startswith("api/") or full_path == "api":
            raise HTTPException(status_code=404, detail="API endpoint not found.")
        candidate = (FRONTEND_DIST / full_path).resolve()
        if full_path and candidate.is_relative_to(FRONTEND_DIST) and candidate.is_file():
            return FileResponse(candidate)
        return FileResponse(FRONTEND_DIST / "index.html")
else:
    @app.get("/", tags=["Health"])
    def root():
        return api_info()
