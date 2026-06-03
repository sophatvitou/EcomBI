from sqlalchemy import Column, Integer, Text, Numeric, BigInteger
from app.database import Base


# ---------------------------------------------------------------------------
# stg_cart_items (staging view — used for ML recommendation endpoint)
# ---------------------------------------------------------------------------
class StgCartItems(Base):
    __tablename__ = "stg_cart_items"
    __table_args__ = {"schema": "marts"}   # search_path covers this but explicit is safer

    cart_id    = Column(Integer, primary_key=True)
    product_id = Column(Integer, primary_key=True)
    unit_price = Column(Numeric)
    quantity   = Column(Integer)


class ProductRecommendations(Base):
    __tablename__ = "product_recommendations"
    __table_args__ = {"schema": "marts"}

    source_item_id      = Column(Integer, primary_key=True)
    recommended_item_id = Column(Integer, primary_key=True)
    support             = Column(Numeric)
    confidence          = Column(Numeric)
    lift                = Column(Numeric)


class MartCategorySummary(Base):
    __tablename__ = "mart_category_summary"
    __table_args__ = {"schema": "marts"}

    category          = Column(Text, primary_key=True)
    total_products    = Column(BigInteger)
    avg_price         = Column(Numeric)
    avg_rating        = Column(Numeric)
    total_units_sold  = Column(BigInteger)
    total_revenue     = Column(Numeric)


class MartDiscountAnalysis(Base):
    __tablename__ = "mart_discount_analysis"
    __table_args__ = {"schema": "marts"}

    category              = Column(Text, primary_key=True)
    gross_revenue         = Column(Numeric)
    net_revenue           = Column(Numeric)
    total_discount_given  = Column(Numeric)
    discount_percentage   = Column(Numeric)


class MartGenderInsights(Base):
    __tablename__ = "mart_gender_insights"
    __table_args__ = {"schema": "marts"}

    gender                = Column(Text, primary_key=True)
    total_customers       = Column(BigInteger)
    total_orders          = Column(BigInteger)
    total_spent           = Column(Numeric)
    avg_order_value       = Column(Numeric)
    total_after_discount  = Column(Numeric)


class MartLocationInsights(Base):
    __tablename__ = "mart_location_insights"
    __table_args__ = {"schema": "marts"}

    state             = Column(Text, primary_key=True)
    city              = Column(Text, primary_key=True)
    total_customers   = Column(BigInteger)
    total_orders      = Column(BigInteger)
    total_revenue     = Column(Numeric)
    avg_order_value   = Column(Numeric)


class MartProductPairs(Base):
    __tablename__ = "mart_product_pairs"
    __table_args__ = {"schema": "marts"}

    product_a_id          = Column(Integer, primary_key=True)
    product_a_name        = Column(Text)
    product_a_category    = Column(Text)
    product_b_id          = Column(Integer, primary_key=True)
    product_b_name        = Column(Text)
    product_b_category    = Column(Text)
    times_bought_together = Column(BigInteger)
    product_a_total_carts = Column(BigInteger)
    confidence_score      = Column(Numeric)


class MartRevenue(Base):
    __tablename__ = "mart_revenue"
    __table_args__ = {"schema": "marts"}

    cart_id            = Column(Integer, primary_key=True)
    user_id            = Column(Integer)
    total_items        = Column(Integer)
    total_amount       = Column(Numeric)
    discounted_amount  = Column(Numeric)
    discount_savings   = Column(Numeric)


class MartTopProducts(Base):
    __tablename__ = "mart_top_products"
    __table_args__ = {"schema": "marts"}

    product_id           = Column(Integer, primary_key=True)
    title                = Column(Text)
    category             = Column(Text)
    brand                = Column(Text)
    price                = Column(Numeric)
    rating               = Column(Numeric)
    stock_level          = Column(Integer)
    total_quantity_sold  = Column(BigInteger)
    total_revenue        = Column(Numeric)


class MartUserOrders(Base):
    __tablename__ = "mart_user_orders"
    __table_args__ = {"schema": "marts"}

    user_id               = Column(Integer, primary_key=True)
    first_name            = Column(Text)
    last_name             = Column(Text)
    city                  = Column(Text)
    state                 = Column(Text)
    gender                = Column(Text)
    total_orders          = Column(BigInteger)
    total_spent           = Column(Numeric)
    total_after_discount  = Column(Numeric)

class StgProducts(Base):
    __tablename__ = "stg_products"
    __table_args__ = {"schema": "marts"}  

    product_id  = Column(Integer, primary_key=True)
    title       = Column(Text)
    category    = Column(Text)
    brand       = Column(Text)
    price       = Column(Numeric)
    rating      = Column(Numeric)
    stock_level = Column(Integer)
