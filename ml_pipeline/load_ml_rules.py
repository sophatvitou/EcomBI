import logging
import time
from contextlib import contextmanager
from dataclasses import dataclass, field

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError, SQLAlchemyError

# ─────────────────────────────────────────
# Logging Setup
# ─────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("ml_pipeline.save_rules")


# ─────────────────────────────────────────
# Config
# ─────────────────────────────────────────
@dataclass
class DBConfig:
    host: str = "postgres"
    port: int = 5432
    user: str = "admin"
    password: str = "admin123"
    database: str = "ecommerce_db"
    schema: str = "marts"
    table: str = "product_recommendations"
    pool_size: int = 5
    chunk_size: int = 1000

    @property
    def url(self) -> str:
        return f"postgresql://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}"


# ─────────────────────────────────────────
# Validation
# ─────────────────────────────────────────
REQUIRED_COLUMNS = {"source_item_id", "recommended_item_id", "support", "confidence", "lift"}

def validate_rules_df(df: pd.DataFrame) -> None:
    """Validate schema, types, and value ranges before writing to DB."""
    if df is None or df.empty:
        raise ValueError("DataFrame is None or empty — nothing to save.")

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"DataFrame is missing required columns: {missing}")

    if df.duplicated(subset=["source_item_id", "recommended_item_id"]).any():
        logger.warning("Duplicate (source, recommended) pairs found — they will be written as-is.")

    for col in ("support", "confidence", "lift"):
        if not pd.api.types.is_numeric_dtype(df[col]):
            raise TypeError(f"Column '{col}' must be numeric, got {df[col].dtype}.")

    out_of_range = df[(df["confidence"] < 0) | (df["confidence"] > 1)]
    if not out_of_range.empty:
        raise ValueError(f"'confidence' must be in [0, 1]. Found {len(out_of_range)} bad rows.")

    logger.info("DataFrame validation passed — %d rows, %d columns.", len(df), len(df.columns))


# ─────────────────────────────────────────
# Engine
# ─────────────────────────────────────────
@contextmanager
def get_engine(config: DBConfig):
    """Context manager that creates and cleanly disposes the SQLAlchemy engine."""
    engine = create_engine(
        config.url,
        pool_size=config.pool_size,
        pool_pre_ping=True,   # drops stale connections before use
    )
    try:
        yield engine
    finally:
        engine.dispose()
        logger.debug("Database engine disposed.")


# ─────────────────────────────────────────
# Core Save Function
# ─────────────────────────────────────────
def save_rules_to_postgres(
    rules_df: pd.DataFrame,
    config: DBConfig | None = None,
    if_exists: str = "replace",
) -> None:
    """
    Validate and persist ML association rules to PostgreSQL.

    Args:
        rules_df:  DataFrame with columns: source_item_id, recommended_item_id,
                   support, confidence, lift.
        config:    DBConfig instance (defaults to DBConfig()).
        if_exists: pandas to_sql strategy — 'replace' (default) or 'append'.
    """
    config = config or DBConfig()

    validate_rules_df(rules_df)

    logger.info("Connecting to PostgreSQL at %s:%d …", config.host, config.port)

    try:
        with get_engine(config) as engine:

            # Verify connectivity before doing any real work
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            logger.info("Connection verified.")

            start = time.perf_counter()

            rules_df.to_sql(
                name=config.table,
                schema=config.schema,
                con=engine,
                if_exists=if_exists,
                index=False,
                method="multi",           # sends rows in bulk INSERT statements
                chunksize=config.chunk_size,
            )

            elapsed = time.perf_counter() - start
            logger.info(
                "Saved %d rows to '%s.%s' in %.2fs.",
                len(rules_df), config.schema, config.table, elapsed,
            )

    except OperationalError as e:
        logger.error("Could not connect to the database. Is it running? Detail: %s", e)
        raise
    except SQLAlchemyError as e:
        logger.error("Database error while saving rules: %s", e)
        raise
    except Exception as e:
        logger.exception("Unexpected error: %s", e)
        raise


# ─────────────────────────────────────────
# Smoke Test
# ─────────────────────────────────────────
if __name__ == "__main__":
    fake_data = {
        "source_item_id":      [14, 14, 55],
        "recommended_item_id": [55, 12, 14],
        "support":             [0.05, 0.02, 0.05],
        "confidence":          [0.80, 0.45, 0.70],
        "lift":                [3.2,  1.5,  3.2],
    }

    fake_df = pd.DataFrame(fake_data)

    logger.info("Smoke-test DataFrame:\n%s", fake_df.to_string(index=False))
    logger.info("%s", "-" * 40)

    # Override host to 'localhost' if running outside Docker
    config = DBConfig(host="postgres")

    save_rules_to_postgres(fake_df, config=config)