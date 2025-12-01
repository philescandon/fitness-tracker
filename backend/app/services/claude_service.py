"""
Claude AI integration service for natural language processing and insights.
"""
import json
from anthropic import Anthropic
from app.config import ANTHROPIC_API_KEY, CLAUDE_MODEL

client = Anthropic(api_key=ANTHROPIC_API_KEY)


def parse_meal_description(description: str) -> dict:
    """
    Use Claude to parse a natural language meal description into structured nutrition data.

    Example: "I had a chicken sandwich with fries and a coke for lunch"
    Returns: {foods: [...], calories: 850, protein: 35, carbs: 95, fat: 32, ...}
    """
    prompt = f"""Parse this meal description into structured nutrition data.
Provide realistic estimates for a typical serving.

Meal description: "{description}"

Respond with ONLY valid JSON in this exact format:
{{
    "foods": [
        {{"name": "food item", "portion": "amount", "calories": 0, "protein": 0, "carbs": 0, "fat": 0}}
    ],
    "totals": {{
        "calories": 0,
        "protein": 0,
        "carbs": 0,
        "fat": 0,
        "fiber": 0
    }},
    "meal_type": "breakfast|lunch|dinner|snack"
}}"""

    try:
        response = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]
        )
        result = json.loads(response.content[0].text)
        return result
    except json.JSONDecodeError:
        return {"error": "Could not parse meal", "raw_response": response.content[0].text}
    except Exception as e:
        print(f"Claude API error: {e}")
        return {"error": str(e), "totals": {}, "foods": []}


def parse_workout_description(description: str) -> dict:
    """
    Use Claude to parse a natural language workout description into structured data.

    Example: "Did 30 minutes on the treadmill and some bicep curls"
    Returns: {exercises: [...], duration: 45, calories_burned: 300, ...}
    """
    prompt = f"""Parse this workout description into structured exercise data.
Provide realistic estimates for calories burned.

Workout description: "{description}"

Respond with ONLY valid JSON in this exact format:
{{
    "exercises": [
        {{"name": "exercise", "sets": null, "reps": null, "duration_minutes": null, "calories_burned": 0}}
    ],
    "totals": {{
        "duration_minutes": 0,
        "calories_burned": 0
    }},
    "workout_type": "strength|cardio|flexibility|mixed"
}}"""

    response = client.messages.create(
        model=CLAUDE_MODEL,
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )

    try:
        return json.loads(response.content[0].text)
    except json.JSONDecodeError:
        return {"error": "Could not parse workout", "raw_response": response.content[0].text}


def generate_insights(meals: list, workouts: list, measurements: list, question: str = None) -> str:
    """
    Use Claude to generate insights from fitness data.

    Can answer specific questions or provide general analysis.
    """
    data_summary = f"""
Here is my fitness data for analysis:

MEALS ({len(meals)} entries):
{json.dumps(meals, indent=2, default=str)}

WORKOUTS ({len(workouts)} entries):
{json.dumps(workouts, indent=2, default=str)}

MEASUREMENTS ({len(measurements)} entries):
{json.dumps(measurements, indent=2, default=str)}
"""

    if question:
        prompt = f"""{data_summary}

Based on this data, please answer: {question}

Provide specific, actionable insights based on the actual data provided."""
    else:
        prompt = f"""{data_summary}

Analyze this fitness data and provide:
1. A brief summary of eating and exercise patterns
2. Positive observations
3. Areas for improvement
4. 2-3 specific, actionable recommendations

Be encouraging but honest. Keep the response concise."""

    response = client.messages.create(
        model=CLAUDE_MODEL,
        max_tokens=2048,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.content[0].text


def generate_weekly_summary(meals: list, workouts: list, measurements: list) -> str:
    """Generate a narrative weekly summary report."""
    prompt = f"""Create a friendly weekly fitness summary based on this data:

MEALS: {json.dumps(meals, indent=2, default=str)}
WORKOUTS: {json.dumps(workouts, indent=2, default=str)}
MEASUREMENTS: {json.dumps(measurements, indent=2, default=str)}

Write a brief, encouraging summary (3-4 paragraphs) covering:
- Overall nutrition patterns and highlights
- Exercise consistency and achievements
- Progress toward goals (if any measurements show trends)
- One focus area for next week

Keep it personal and motivating, like a supportive coach."""

    response = client.messages.create(
        model=CLAUDE_MODEL,
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.content[0].text
