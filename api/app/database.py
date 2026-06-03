import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# ---------------------------------------------------------------------------
# Connection string — reads from environment variables (same .env as Airflow)
# ---------------------------------------------------------------------------
DB_USER     = os.getenv("API_DB_USER")
DB_PASSWORD = os.getenv("API_DB_PASSWORD")
DB_HOST     = os.getenv("API_DB_HOST")
DB_PORT     = os.getenv("API_DB_PORT")       # exposed port in docker-compose
DB_NAME     = os.getenv("API_DB_NAME")

DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# ---------------------------------------------------------------------------
# Engine
# ---------------------------------------------------------------------------
engine = create_engine(
    DATABASE_URL,
    connect_args={"options": "-csearch_path=marts"},  # always query the marts schema
    pool_pre_ping=True,   # auto-reconnect if connection drops
    echo=False,           # set True to print SQL queries for debugging
)

# ---------------------------------------------------------------------------
# Session factory
# ---------------------------------------------------------------------------
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# ---------------------------------------------------------------------------
# Base class for ORM models (used in models.py later)
# ---------------------------------------------------------------------------
Base = declarative_base()

# ---------------------------------------------------------------------------
# Dependency — used in every router with FastAPI's Depends()
# ---------------------------------------------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
