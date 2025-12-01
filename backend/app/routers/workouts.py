"""
Workouts API router - CRUD operations for workout tracking.
"""
import json
from datetime import datetime
from typing import List
from fastapi import APIRouter, HTTPException

from app.models.database import get_db
from app.models.schemas import WorkoutCreate, WorkoutResponse
from app.services.claude_service import parse_workout_description

router = APIRouter()


@router.post("/", response_model=WorkoutResponse)
async def create_workout(workout: WorkoutCreate):
    """
    Log a new workout using natural language description.
    Claude AI parses the description into structured exercise data.
    """
    # Use Claude to parse the workout description
    parsed = parse_workout_description(workout.description)

    totals = parsed.get("totals", {})
    exercises = parsed.get("exercises", [])
    detected_workout_type = parsed.get("workout_type")

    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO workouts (
                description, workout_type, duration_minutes, calories_burned,
                exercises, notes, logged_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            workout.description,
            workout.workout_type or detected_workout_type,
            workout.duration_minutes or totals.get("duration_minutes"),
            totals.get("calories_burned"),
            json.dumps(exercises),
            workout.notes,
            workout.logged_at or datetime.now()
        ))

        workout_id = cursor.lastrowid

        # Fetch the created workout
        cursor.execute("SELECT * FROM workouts WHERE id = ?", (workout_id,))
        row = cursor.fetchone()

    return dict(row)


@router.get("/", response_model=List[WorkoutResponse])
async def get_workouts(days: int = 7, limit: int = 100):
    """Get workouts from the last N days."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM workouts
            WHERE logged_at >= datetime('now', ?)
            ORDER BY logged_at DESC
            LIMIT ?
        """, (f"-{days} days", limit))

        return [dict(row) for row in cursor.fetchall()]


@router.get("/{workout_id}", response_model=WorkoutResponse)
async def get_workout(workout_id: int):
    """Get a specific workout by ID."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM workouts WHERE id = ?", (workout_id,))
        row = cursor.fetchone()

    if not row:
        raise HTTPException(status_code=404, detail="Workout not found")

    return dict(row)


@router.delete("/{workout_id}")
async def delete_workout(workout_id: int):
    """Delete a workout."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM workouts WHERE id = ?", (workout_id,))

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Workout not found")

    return {"message": "Workout deleted"}
