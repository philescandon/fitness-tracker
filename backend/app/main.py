"""
Fitness Tracker API - Main FastAPI Application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import meals, workouts, insights, profile
from app.models.database import create_tables

app = FastAPI(
    title="Fitness Tracker API",
    description="Personal fitness and nutrition tracking with AI insights",
    version="1.0.0"
)

# CORS configuration for Streamlit frontend and PWA
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup():
    """Initialize database tables on startup."""
    create_tables()


@app.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "healthy", "app": "Fitness Tracker API"}


# Include routers
app.include_router(meals.router, prefix="/api/meals", tags=["Meals"])
app.include_router(workouts.router, prefix="/api/workouts", tags=["Workouts"])
app.include_router(insights.router, prefix="/api/insights", tags=["AI Insights"])
app.include_router(profile.router, prefix="/api/profile", tags=["Profile & Measurements"])
