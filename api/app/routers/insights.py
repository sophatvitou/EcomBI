from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app import models, schemas

router = APIRouter()


# ---------------------------------------------------------------------------
# GET /api/insights/gender
# Returns spending breakdown by gender
# ---------------------------------------------------------------------------
@router.get("/gender", response_model=List[schemas.GenderInsights])
def get_gender_insights(
    db: Session = Depends(get_db),
):
    return (
        db.query(models.MartGenderInsights)
        .order_by(models.MartGenderInsights.total_spent.desc())
        .all()
    )


# ---------------------------------------------------------------------------
# GET /api/insights/location
# Returns revenue breakdown by location, optional filter by state
# ---------------------------------------------------------------------------
@router.get("/location", response_model=List[schemas.LocationInsights])
def get_location_insights(
    state: Optional[str] = Query(None, description="Filter by state"),
    limit: int = Query(50, ge=1, le=500, description="Number of results"),
    db: Session = Depends(get_db),
):
    query = db.query(models.MartLocationInsights)
    if state:
        query = query.filter(models.MartLocationInsights.state == state)
    return query.order_by(models.MartLocationInsights.total_revenue.desc()).limit(limit).all()
