from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app import models, schemas

router = APIRouter()


# ---------------------------------------------------------------------------
# GET /api/products/top
# Returns top-selling products, optional filter by category
# ---------------------------------------------------------------------------
@router.get("/top", response_model=List[schemas.TopProduct])
def get_top_products(
    category: Optional[str] = Query(None, description="Filter by category"),
    limit: int = Query(10, ge=1, le=100, description="Number of results"),
    db: Session = Depends(get_db),
):
    query = db.query(models.MartTopProducts)
    if category:
        query = query.filter(models.MartTopProducts.category == category)
    return query.order_by(models.MartTopProducts.total_revenue.desc()).limit(limit).all()


# ---------------------------------------------------------------------------
# GET /api/products/pairs
# Returns product pairs frequently bought together
# ---------------------------------------------------------------------------
@router.get("/pairs", response_model=List[schemas.ProductPairs])
def get_product_pairs(
    limit: int = Query(10, ge=1, le=100, description="Number of results"),
    db: Session = Depends(get_db),
):
    return (
        db.query(models.MartProductPairs)
        .order_by(models.MartProductPairs.confidence_score.desc())
        .limit(limit)
        .all()
    )
