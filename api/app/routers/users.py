from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app import models, schemas

router = APIRouter()


# ---------------------------------------------------------------------------
# GET /api/users/orders
# Returns all user orders, optional filter by city or state
# ---------------------------------------------------------------------------
@router.get("/orders", response_model=List[schemas.UserOrders])
def get_user_orders(
    city: Optional[str]  = Query(None, description="Filter by city"),
    state: Optional[str] = Query(None, description="Filter by state"),
    gender: Optional[str] = Query(None, description="Filter by gender"),
    limit: int = Query(50, ge=1, le=500, description="Number of results"),
    db: Session = Depends(get_db),
):
    query = db.query(models.MartUserOrders)
    if city:
        query = query.filter(models.MartUserOrders.city == city)
    if state:
        query = query.filter(models.MartUserOrders.state == state)
    if gender:
        query = query.filter(models.MartUserOrders.gender == gender)
    return query.order_by(models.MartUserOrders.total_spent.desc()).limit(limit).all()


# ---------------------------------------------------------------------------
# GET /api/users/orders/{user_id}
# Returns a single user's order summary
# ---------------------------------------------------------------------------
@router.get("/orders/{user_id}", response_model=schemas.UserOrders)
def get_user_order_by_id(
    user_id: int,
    db: Session = Depends(get_db),
):
    user = (
        db.query(models.MartUserOrders)
        .filter(models.MartUserOrders.user_id == user_id)
        .first()
    )
    if not user:
        raise HTTPException(status_code=404, detail=f"User {user_id} not found")
    return user
