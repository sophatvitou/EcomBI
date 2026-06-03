from pydantic import BaseModel
from typing import Optional


# ---------------------------------------------------------------------------
# stg_cart_items (staging view — used for ML training data)
# ---------------------------------------------------------------------------
class CartItem(BaseModel):
    cart_id: int
    product_id: int
    unit_price: float
    quantity: int

    class Config:
        from_attributes = True


# ---------------------------------------------------------------------------
# product_recommendations (ML output) — enriched with product names
# ---------------------------------------------------------------------------
class Recommendation(BaseModel):
    source_item_id: int
    source_item_name: Optional[str] = None
    source_item_category: Optional[str] = None
    recommended_item_id: int
    recommended_item_name: Optional[str] = None
    recommended_item_category: Optional[str] = None
    recommended_item_brand: Optional[str] = None
    recommended_item_price: Optional[float] = None
    recommended_item_rating: Optional[float] = None
    support: float
    confidence: float
    lift: float

    class Config:
        from_attributes = False   # we return dicts from the router, not ORM objects


# ---------------------------------------------------------------------------
# mart_category_summary
# ---------------------------------------------------------------------------
class CategorySummary(BaseModel):
    category: str
    total_products: int
    avg_price: float
    avg_rating: float
    total_units_sold: int
    total_revenue: float

    class Config:
        from_attributes = True


# ---------------------------------------------------------------------------
# mart_discount_analysis
# ---------------------------------------------------------------------------
class DiscountAnalysis(BaseModel):
    category: str
    gross_revenue: float
    net_revenue: float
    total_discount_given: float
    discount_percentage: float

    class Config:
        from_attributes = True


# ---------------------------------------------------------------------------
# mart_gender_insights
# ---------------------------------------------------------------------------
class GenderInsights(BaseModel):
    gender: str
    total_customers: int
    total_orders: int
    total_spent: float
    avg_order_value: float
    total_after_discount: float

    class Config:
        from_attributes = True


# ---------------------------------------------------------------------------
# mart_location_insights
# ---------------------------------------------------------------------------
class LocationInsights(BaseModel):
    state: str
    city: str
    total_customers: int
    total_orders: int
    total_revenue: float
    avg_order_value: float

    class Config:
        from_attributes = True


# ---------------------------------------------------------------------------
# mart_product_pairs
# ---------------------------------------------------------------------------
class ProductPairs(BaseModel):
    product_a_id: int
    product_a_name: str
    product_a_category: str
    product_b_id: int
    product_b_name: str
    product_b_category: str
    times_bought_together: int
    product_a_total_carts: int
    confidence_score: float

    class Config:
        from_attributes = True


# ---------------------------------------------------------------------------
# mart_revenue
# ---------------------------------------------------------------------------
class Revenue(BaseModel):
    cart_id: int
    user_id: int
    total_items: int
    total_amount: float
    discounted_amount: float
    discount_savings: float

    class Config:
        from_attributes = True


# ---------------------------------------------------------------------------
# mart_top_products
# ---------------------------------------------------------------------------
class TopProduct(BaseModel):
    product_id: int
    title: str
    category: str
    brand: str
    price: float
    rating: float
    stock_level: int
    total_quantity_sold: int
    total_revenue: float

    class Config:
        from_attributes = True


# ---------------------------------------------------------------------------
# mart_user_orders
# ---------------------------------------------------------------------------
class UserOrders(BaseModel):
    user_id: int
    first_name: str
    last_name: str
    city: str
    state: str
    gender: str
    total_orders: int
    total_spent: float
    total_after_discount: float

    class Config:
        from_attributes = True