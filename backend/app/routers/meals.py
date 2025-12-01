"""
Meals API router - CRUD operations for meal tracking.
"""
import json
from datetime import datetime
from typing import List
from fastapi import APIRouter, HTTPException

from app.models.database import get_db
from app.models.schemas import MealCreate, MealResponse
from app.services.claude_service import parse_meal_description

router = APIRouter()


@router.post("/", response_model=MealResponse)
async def create_meal(meal: MealCreate):
    """
    Log a new meal using natural language description.
    Claude AI parses the description into nutrition data.
    """
    # Use Claude to parse the meal description
    parsed = parse_meal_description(meal.description)

    totals = parsed.get("totals", {})
    foods = parsed.get("foods", [])
    detected_meal_type = parsed.get("meal_type")

    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO meals (
                description, meal_type, calories, protein, carbs, fat, fiber,
                parsed_foods, notes, logged_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            meal.description,
            meal.meal_type or detected_meal_type,
            totals.get("calories"),
            totals.get("protein"),
            totals.get("carbs"),
            totals.get("fat"),
            totals.get("fiber"),
            json.dumps(foods),
            meal.notes,
            meal.logged_at or datetime.now()
        ))

        meal_id = cursor.lastrowid

        # Fetch the created meal
        cursor.execute("SELECT * FROM meals WHERE id = ?", (meal_id,))
        row = cursor.fetchone()

    return dict(row)


@router.get("/", response_model=List[MealResponse])
async def get_meals(days: int = 7, limit: int = 100):
    """Get meals from the last N days."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM meals
            WHERE logged_at >= datetime('now', ?)
            ORDER BY logged_at DESC
            LIMIT ?
        """, (f"-{days} days", limit))

        return [dict(row) for row in cursor.fetchall()]


@router.get("/{meal_id}", response_model=MealResponse)
async def get_meal(meal_id: int):
    """Get a specific meal by ID."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM meals WHERE id = ?", (meal_id,))
        row = cursor.fetchone()

    if not row:
        raise HTTPException(status_code=404, detail="Meal not found")

    return dict(row)


@router.delete("/{meal_id}")
async def delete_meal(meal_id: int):
    """Delete a meal."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM meals WHERE id = ?", (meal_id,))

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Meal not found")

    return {"message": "Meal deleted"}
