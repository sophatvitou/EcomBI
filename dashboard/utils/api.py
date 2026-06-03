"""
Central API helper — all pages import from here.
Set API_BASE_URL as an environment variable to point to your FastAPI server.
"""
import os
import requests
import streamlit as st

BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")


def _get(endpoint: str, params: dict = None) -> list | dict | None:
    """GET request with Streamlit error handling."""
    try:
        url = f"{BASE_URL}{endpoint}"
        resp = requests.get(url, params=params, timeout=15)
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.ConnectionError:
        st.error(
            f"⚠️ Cannot connect to the API at **{BASE_URL}**. "
            "Make sure the FastAPI server is running."
        )
        return None
    except requests.exceptions.HTTPError as e:
        st.error(f"API error {e.response.status_code}: {e.response.text}")
        return None
    except Exception as e:
        st.error(f"Unexpected error: {e}")
        return None


# ── Products ──────────────────────────────────────────────────────────────────
def get_top_products(category: str = None, limit: int = 20):
    params = {"limit": limit}
    if category:
        params["category"] = category
    return _get("/api/products/top", params)


def get_product_pairs(limit: int = 20):
    return _get("/api/products/pairs", {"limit": limit})


# ── Sales ─────────────────────────────────────────────────────────────────────
def get_cart_items(limit: int = 5000):
    return _get("/api/sales/cart-items", {"limit": limit})


def get_revenue(user_id: int = None, limit: int = 200):
    params = {"limit": limit}
    if user_id:
        params["user_id"] = user_id
    return _get("/api/sales/revenue", params)


def get_category_summary():
    return _get("/api/sales/categories")


def get_discount_analysis():
    return _get("/api/sales/discounts")


# ── Insights ──────────────────────────────────────────────────────────────────
def get_gender_insights():
    return _get("/api/insights/gender")


def get_location_insights(state: str = None, limit: int = 200):
    params = {"limit": limit}
    if state:
        params["state"] = state
    return _get("/api/insights/location", params)


# ── Users ─────────────────────────────────────────────────────────────────────
def get_user_orders(city=None, state=None, gender=None, limit=100):
    params = {"limit": limit}
    if city:   params["city"]   = city
    if state:  params["state"]  = state
    if gender: params["gender"] = gender
    return _get("/api/users/orders", params)


# ── Recommendations ───────────────────────────────────────────────────────────
def get_all_recommendations(min_confidence: float = 0.0, min_lift: float = 0.0, limit: int = 1000):
    """
    Returns all pre-computed rules from the DB mart.
    API max limit is 1000. Each row now includes product names,
    category, brand, price, and rating — joined in the router.
    """
    return _get("/api/recommendations", {
        "min_confidence": min_confidence,
        "min_lift":       min_lift,
        "limit":          min(limit, 1000),
    })


def get_recommendations_for_product(product_id: int, limit: int = 10):
    """
    Returns recommendations for one source product.
    API max limit is 100. Includes full product info for each recommendation.
    """
    return _get(f"/api/recommendations/{product_id}", {"limit": min(limit, 100)})