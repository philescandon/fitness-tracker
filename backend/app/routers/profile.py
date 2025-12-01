"""
Profile and Measurements API router - manage user profile and weight tracking.
"""
from datetime import datetime
from typing import List
from fastapi import APIRouter, HTTPException

from app.models.database import get_db
from app.models.schemas import (
    UserProfileCreate, UserProfileResponse,
    MeasurementCreate, MeasurementResponse
)

router = APIRouter()


# ==================== User Profile ====================

@router.get("/", response_model=UserProfileResponse)
async def get_profile():
    """Get the user profile (creates default if none exists)."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM user_profile ORDER BY id DESC LIMIT 1")
        row = cursor.fetchone()

        if not row:
            # Create default profile
            cursor.execute("""
                INSERT INTO user_profile (name, age, height, target_weight, activity_level, updated_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, ("User", None, None, None, "moderate", datetime.now()))
            conn.commit()
            cursor.execute("SELECT * FROM user_profile ORDER BY id DESC LIMIT 1")
            row = cursor.fetchone()

    return dict(row)


@router.put("/", response_model=UserProfileResponse)
async def update_profile(profile: UserProfileCreate):
    """Update the user profile."""
    with get_db() as conn:
        cursor = conn.cursor()

        # Check if profile exists
        cursor.execute("SELECT id FROM user_profile ORDER BY id DESC LIMIT 1")
        existing = cursor.fetchone()

        if existing:
            cursor.execute("""
                UPDATE user_profile
                SET name = ?, age = ?, height = ?, target_weight = ?, activity_level = ?, updated_at = ?
                WHERE id = ?
            """, (
                profile.name,
                profile.age,
                profile.height,
                profile.target_weight,
                profile.activity_level,
                datetime.now(),
                existing['id']
            ))
        else:
            cursor.execute("""
                INSERT INTO user_profile (name, age, height, target_weight, activity_level, updated_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                profile.name,
                profile.age,
                profile.height,
                profile.target_weight,
                profile.activity_level,
                datetime.now()
            ))

        conn.commit()
        cursor.execute("SELECT * FROM user_profile ORDER BY id DESC LIMIT 1")
        row = cursor.fetchone()

    return dict(row)


# ==================== Measurements (Weight Tracking) ====================

@router.post("/measurements/", response_model=MeasurementResponse)
async def create_measurement(measurement: MeasurementCreate):
    """Log a new weight/measurement."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO measurements (weight, body_fat_percentage, notes, measured_at)
            VALUES (?, ?, ?, ?)
        """, (
            measurement.weight,
            measurement.body_fat_percentage,
            measurement.notes,
            measurement.measured_at or datetime.now()
        ))

        measurement_id = cursor.lastrowid
        cursor.execute("SELECT * FROM measurements WHERE id = ?", (measurement_id,))
        row = cursor.fetchone()

    return dict(row)


@router.get("/measurements/", response_model=List[MeasurementResponse])
async def get_measurements(days: int = 90, limit: int = 100):
    """Get measurements from the last N days."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM measurements
            WHERE measured_at >= datetime('now', ?)
            ORDER BY measured_at DESC
            LIMIT ?
        """, (f"-{days} days", limit))

        return [dict(row) for row in cursor.fetchall()]


@router.get("/measurements/latest", response_model=MeasurementResponse)
async def get_latest_measurement():
    """Get the most recent measurement."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM measurements ORDER BY measured_at DESC LIMIT 1")
        row = cursor.fetchone()

    if not row:
        raise HTTPException(status_code=404, detail="No measurements found")

    return dict(row)


@router.delete("/measurements/{measurement_id}")
async def delete_measurement(measurement_id: int):
    """Delete a measurement."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM measurements WHERE id = ?", (measurement_id,))

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Measurement not found")

    return {"message": "Measurement deleted"}
