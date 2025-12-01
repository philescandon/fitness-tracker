"""
Pydantic schemas for request/response validation.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel


# Meal schemas
class MealCreate(BaseModel):
    description: str
    meal_type: Optional[str] = None  # breakfast, lunch, dinner, snack
    logged_at: Optional[datetime] = None
    notes: Optional[str] = None


class MealResponse(BaseModel):
    id: int
    description: str
    meal_type: Optional[str]
    calories: Optional[int]
    protein: Optional[float]
    carbs: Optional[float]
    fat: Optional[float]
    fiber: Optional[float]
    parsed_foods: Optional[str]
    notes: Optional[str]
    logged_at: datetime
    created_at: datetime


# Workout schemas
class WorkoutCreate(BaseModel):
    description: str
    workout_type: Optional[str] = None  # strength, cardio, flexibility, etc.
    duration_minutes: Optional[int] = None
    logged_at: Optional[datetime] = None
    notes: Optional[str] = None


class WorkoutResponse(BaseModel):
    id: int
    description: str
    workout_type: Optional[str]
    duration_minutes: Optional[int]
    calories_burned: Optional[int]
    exercises: Optional[str]
    notes: Optional[str]
    logged_at: datetime
    created_at: datetime


# Measurement schemas
class MeasurementCreate(BaseModel):
    weight: Optional[float] = None
    body_fat_percentage: Optional[float] = None
    notes: Optional[str] = None
    measured_at: Optional[datetime] = None


class MeasurementResponse(BaseModel):
    id: int
    weight: Optional[float]
    body_fat_percentage: Optional[float]
    notes: Optional[str]
    measured_at: datetime
    created_at: datetime


# User profile schemas
class UserProfileCreate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    height: Optional[float] = None  # in cm or inches
    target_weight: Optional[float] = None
    activity_level: Optional[str] = None  # sedentary, light, moderate, active, very_active


class UserProfileResponse(BaseModel):
    id: int
    name: Optional[str]
    age: Optional[int]
    height: Optional[float]
    target_weight: Optional[float]
    activity_level: Optional[str]
    created_at: datetime
    updated_at: datetime


# Insight request schemas
class InsightRequest(BaseModel):
    question: Optional[str] = None
    days: int = 7  # How many days of data to analyze


class InsightResponse(BaseModel):
    insight: str
    data_summary: Optional[dict] = None
