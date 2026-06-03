from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import Column, Integer, Text, Numeric
from typing import List

from app.database import get_db
from app import models, schemas

router = APIRouter()


# ---------------------------------------------------------------------------
# Inline StgProducts model — add this to your app/models.py instead
# and remove it from here once done.
#


# ---------------------------------------------------------------------------
# Helper: merge rule row + product rows into response dict
# ---------------------------------------------------------------------------
def _build_rec_dict(rec, src_prod, rec_prod) -> dict:
    return {
        "source_item_id":            rec.source_item_id,
        "source_item_name":          src_prod.title    if src_prod else None,
        "source_item_category":      src_prod.category if src_prod else None,
        "recommended_item_id":       rec.recommended_item_id,
        "recommended_item_name":     rec_prod.title    if rec_prod else None,
        "recommended_item_category": rec_prod.category if rec_prod else None,
        "recommended_item_brand":    rec_prod.brand    if rec_prod else None,
        "recommended_item_price":    float(rec_prod.price)  if rec_prod else None,
        "recommended_item_rating":   float(rec_prod.rating) if rec_prod else None,
        "support":    float(rec.support),
        "confidence": float(rec.confidence),
        "lift":       float(rec.lift),
    }


def _fetch_products(db: Session, ids: set) -> dict:
    """Bulk fetch from stg_products by a set of IDs. Returns {product_id: row}."""
    if not ids:
        return {}
    return {
        p.product_id: p
        for p in db.query(models.StgProducts)
        .filter(models.StgProducts.product_id.in_(ids))
        .all()
    }


# ---------------------------------------------------------------------------
# GET /api/recommendations
# ---------------------------------------------------------------------------
@router.get("/", response_model=List[schemas.Recommendation])
def get_all_recommendations(
    min_confidence: float = Query(0.0, ge=0.0, le=1.0),
    min_lift: float = Query(0.0, ge=0.0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    rows = (
        db.query(models.ProductRecommendations)
        .filter(
            models.ProductRecommendations.confidence >= min_confidence,
            models.ProductRecommendations.lift >= min_lift,
        )
        .order_by(models.ProductRecommendations.lift.desc())
        .limit(limit)
        .all()
    )

    all_ids = {r.source_item_id for r in rows} | {r.recommended_item_id for r in rows}
    products = _fetch_products(db, all_ids)

    return [
        _build_rec_dict(r, products.get(r.source_item_id),
                           products.get(r.recommended_item_id))
        for r in rows
    ]


# ---------------------------------------------------------------------------
# GET /api/recommendations/{product_id}
# ---------------------------------------------------------------------------
@router.get("/{product_id}", response_model=List[schemas.Recommendation])
def get_recommendations_for_product(
    product_id: int,
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    rows = (
        db.query(models.ProductRecommendations)
        .filter(models.ProductRecommendations.source_item_id == product_id)
        .order_by(models.ProductRecommendations.confidence.desc())
        .limit(limit)
        .all()
    )

    if not rows:
        return []

    all_ids = {product_id} | {r.recommended_item_id for r in rows}
    products = _fetch_products(db, all_ids)

    return [
        _build_rec_dict(r, products.get(r.source_item_id),
                           products.get(r.recommended_item_id))
        for r in rows
    ]