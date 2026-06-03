from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app.routers import products, sales, users, insights, recommendations

# ---------------------------------------------------------------------------
# Create tables if they don't exist (safe for read-only mart tables)
# ---------------------------------------------------------------------------
Base.metadata.create_all(bind=engine)

# ---------------------------------------------------------------------------
# App instance
# ---------------------------------------------------------------------------
app = FastAPI(
    title="Ecommerce Data API",
    description="REST API serving analytics from dbt mart tables in PostgreSQL.",
    version="1.0.0",
)

# ---------------------------------------------------------------------------
# CORS — allow all origins for now (tighten in production)
# ---------------------------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Routers
# ---------------------------------------------------------------------------
app.include_router(products.router,  prefix="/api/products",  tags=["Products"])
app.include_router(sales.router,     prefix="/api/sales",     tags=["Sales"])
app.include_router(users.router,     prefix="/api/users",     tags=["Users"])
app.include_router(insights.router,         prefix="/api/insights",         tags=["Insights"])
app.include_router(recommendations.router,  prefix="/api/recommendations",  tags=["Recommendations"])

# ---------------------------------------------------------------------------
# Root health check
# ---------------------------------------------------------------------------
@app.get("/", tags=["Health"])
def root():
    return {"status": "ok", "message": "Ecommerce Data API is running"}
