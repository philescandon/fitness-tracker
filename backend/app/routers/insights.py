"""
Insights API router - AI-powered analysis and recommendations.
"""
from fastapi import APIRouter

from app.models.database import get_db
from app.models.schemas import InsightRequest, InsightResponse
from app.services.claude_service import generate_insights, generate_weekly_summary

router = APIRouter()


def get_recent_data(days: int):
    """Fetch recent meals, workouts, and measurements."""
    with get_db() as conn:
        cursor = conn.cursor()

        # Get meals
        cursor.execute("""
            SELECT id, description, meal_type, calories, protein, carbs, fat, logged_at
            FROM meals WHERE logged_at >= datetime('now', ?)
            ORDER BY logged_at DESC
        """, (f"-{days} days",))
        meals = [dict(row) for row in cursor.fetchall()]

        # Get workouts
        cursor.execute("""
            SELECT id, description, workout_type, duration_minutes, calories_burned, logged_at
            FROM workouts WHERE logged_at >= datetime('now', ?)
            ORDER BY logged_at DESC
        """, (f"-{days} days",))
        workouts = [dict(row) for row in cursor.fetchall()]

        # Get measurements
        cursor.execute("""
            SELECT id, weight, body_fat_percentage, measured_at
            FROM measurements WHERE measured_at >= datetime('now', ?)
            ORDER BY measured_at DESC
        """, (f"-{days} days",))
        measurements = [dict(row) for row in cursor.fetchall()]

    return meals, workouts, measurements


@router.post("/analyze", response_model=InsightResponse)
async def analyze_data(request: InsightRequest):
    """
    Get AI-powered insights about your fitness data.
    Optionally ask a specific question.
    """
    meals, workouts, measurements = get_recent_data(request.days)

    insight = generate_insights(
        meals=meals,
        workouts=workouts,
        measurements=measurements,
        question=request.question
    )

    return InsightResponse(
        insight=insight,
        data_summary={
            "meals_count": len(meals),
            "workouts_count": len(workouts),
            "measurements_count": len(measurements),
            "days_analyzed": request.days
        }
    )


@router.get("/weekly-summary")
async def weekly_summary():
    """Generate a narrative weekly summary report."""
    meals, workouts, measurements = get_recent_data(days=7)

    summary = generate_weekly_summary(
        meals=meals,
        workouts=workouts,
        measurements=measurements
    )

    return {
        "summary": summary,
        "period": "Last 7 days",
        "data_counts": {
            "meals": len(meals),
            "workouts": len(workouts),
            "measurements": len(measurements)
        }
    }


@router.post("/ask")
async def ask_question(question: str):
    """Ask a specific question about your fitness data."""
    meals, workouts, measurements = get_recent_data(days=30)

    answer = generate_insights(
        meals=meals,
        workouts=workouts,
        measurements=measurements,
        question=question
    )

    return {"question": question, "answer": answer}
