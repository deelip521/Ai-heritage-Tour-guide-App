"""Heritage Guide FastAPI application entry point."""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import admin, ai, auth, culture, destinations, favourites, maps, quizzes, users
from app.core.config import get_settings
from app.database.init_db import init_database

settings = get_settings()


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


@app.get("/", tags=["Health"])
def root():
    return {
        "name": settings.APP_NAME,
        "status": "operational",
        "docs": "/docs",
        "gemini_configured": settings.gemini_configured,
    }


@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok"}
