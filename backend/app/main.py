import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import engine, Base
from .routers import auth, presentations, analysis, progress
from . import config

# ── Create all database tables on startup ─────────────────────────────────────
# This reads all models and creates their tables if they don't exist yet
from .models import User, Presentation, AnalysisResult  # noqa: F401 — needed for table creation
Base.metadata.create_all(bind=engine)

# ── Create uploads directory ──────────────────────────────────────────────────
os.makedirs(config.UPLOAD_DIR, exist_ok=True)

# ── Create FastAPI app ────────────────────────────────────────────────────────
app = FastAPI(
    title="AI Presentation Practice Analyzer",
    description=(
        "A full-stack AI application that helps students and professionals "
        "improve their presentation skills using speech analysis."
    ),
    version="1.0.0",
    docs_url="/docs",       # Swagger UI — visit http://localhost:8000/docs
    redoc_url="/redoc"      # ReDoc UI  — visit http://localhost:8000/redoc
)

# ── CORS Middleware ───────────────────────────────────────────────────────────
# This allows the React frontend (running on port 5173) to talk to this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",   # Vite React dev server
        "http://localhost:3000",   # Alternative React port
    ],
    allow_credentials=True,
    allow_methods=["*"],           # Allow GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],           # Allow all headers including Authorization
)

# ── Include Routers ───────────────────────────────────────────────────────────
app.include_router(auth.router)
app.include_router(presentations.router)
app.include_router(analysis.router)
app.include_router(progress.router)


# ── Root Endpoints ────────────────────────────────────────────────────────────
@app.get("/", tags=["Root"])
def root():
    return {
        "message": "AI Presentation Practice Analyzer API is running!",
        "version": "1.0.0",
        "docs": "http://localhost:8000/docs",
        "status": "healthy"
    }


@app.get("/health", tags=["Root"])
def health_check():
    return {"status": "healthy", "environment": config.ENVIRONMENT}
