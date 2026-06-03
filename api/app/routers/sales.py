from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app import models, schemas

router = APIRouter()


# ---------------------------------------------------------------------------
# GET /api/sales/cart-items
# Returns raw cart item data from stg_cart_items — used for ML training
# ---------------------------------------------------------------------------
@router.get("/cart-items", response_model=List[schemas.CartItem])
def get_cart_items(
    limit: int = Query(2000, ge=1, le=10000, description="Number of results"),
    db: Session = Depends(get_db),
):
    return (
        db.query(models.StgCartItems)
        .limit(limit)
        .all()
    )


# ---------------------------------------------------------------------------
# GET /api/sales/revenue
# Returns revenue per cart, optional filter by user_id
# ---------------------------------------------------------------------------
@router.get("/revenue", response_model=List[schemas.Revenue])
def get_revenue(
    user_id: Optional[int] = Query(None, description="Filter by user ID"),
    limit: int = Query(50, ge=1, le=500, description="Number of results"),
    db: Session = Depends(get_db),
):
    query = db.query(models.MartRevenue)
    if user_id:
        query = query.filter(models.MartRevenue.user_id == user_id)
    return query.order_by(models.MartRevenue.total_amount.desc()).limit(limit).all()


# ---------------------------------------------------------------------------
# GET /api/sales/categories
# Returns summary per product category
# ---------------------------------------------------------------------------
@router.get("/categories", response_model=List[schemas.CategorySummary])
def get_category_summary(
    db: Session = Depends(get_db),
):
    return (
        db.query(models.MartCategorySummary)
        .order_by(models.MartCategorySummary.total_revenue.desc())
        .all()
    )


# ---------------------------------------------------------------------------
# GET /api/sales/discounts
# Returns discount analysis per category
# ---------------------------------------------------------------------------
@router.get("/discounts", response_model=List[schemas.DiscountAnalysis])
def get_discount_analysis(
    db: Session = Depends(get_db),
):
    return (
        db.query(models.MartDiscountAnalysis)
        .order_by(models.MartDiscountAnalysis.discount_percentage.desc())
        .all()
    )
