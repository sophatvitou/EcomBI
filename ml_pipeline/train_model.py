import logging
import pandas as pd
from sqlalchemy import create_engine, text
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import fpgrowth, association_rules
from load_ml_rules import save_rules_to_postgres, DBConfig

logger = logging.getLogger("ml_pipeline.train_model")


def load_features_from_db(config: DBConfig) -> pd.DataFrame:
    """Pull basket features directly from marts instead of a CSV file."""
    engine = create_engine(config.url, pool_pre_ping=True)
    with engine.connect() as conn:
        df = pd.read_sql(
            text("SELECT basket_items_string FROM marts.ml_cart_features"),
            conn,
        )
    engine.dispose()
    logger.info("Loaded %d baskets from database.", len(df))
    return df


def build_transactions(df: pd.DataFrame) -> list[list[str]]:
    return [
        [item.strip() for item in row.split(",")]
        for row in df["basket_items_string"]
    ]


def run_fpgrowth(transactions: list) -> pd.DataFrame:
    te = TransactionEncoder()
    basket_df = pd.DataFrame(
        te.fit(transactions).transform(transactions),
        columns=te.columns_,
    )
    frequent_itemsets = fpgrowth(basket_df, min_support=0.002, use_colnames=True)
    rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.05)
    logger.info("Generated %d association rules.", len(rules))
    return rules


def build_recommendations(rules: pd.DataFrame) -> pd.DataFrame:
    """Vectorized — no row-by-row loop."""
    rows = rules.explode("antecedents").explode("consequents")
    return pd.DataFrame({
        "source_item_id":      rows["antecedents"].astype(int).values,
        "recommended_item_id": rows["consequents"].astype(int).values,
        "support":             rows["support"].astype(float).values,
        "confidence":          rows["confidence"].astype(float).values,
        "lift":                rows["lift"].astype(float).values,
    })


def train(config: DBConfig | None = None) -> None:
    """Entry point called by Airflow (or directly)."""
    config = config or DBConfig()
    df = load_features_from_db(config)
    transactions = build_transactions(df)
    rules = run_fpgrowth(transactions)
    recommendations = build_recommendations(rules)
    save_rules_to_postgres(recommendations, config=config, if_exists="replace")
    logger.info("Training complete.")


if __name__ == "__main__":
    train()