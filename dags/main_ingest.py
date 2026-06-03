import sys
from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator  # <-- Added this import

from fetch_users import fetch_all_users
from fetch_products import fetch_all_products
from fetch_carts import fetch_all_carts
from load_to_postgres import connect_to_db, load_users, load_products, load_carts

# Import ML training functions
sys.path.insert(0, '/opt/airflow/ml_pipeline')
from train_model import train
from load_ml_rules import DBConfig

# ── Task functions ──────────────────────────────────────────

def task_fetch_and_load_users():
    conn = connect_to_db()
    try:
        data = fetch_all_users()
        if data:
            load_users(conn, data)
    finally:
        conn.close()

def task_fetch_and_load_products():
    conn = connect_to_db()
    try:
        data = fetch_all_products()
        if data:
            load_products(conn, data)
    finally:
        conn.close()

def task_fetch_and_load_carts():
    conn = connect_to_db()
    try:
        data = fetch_all_carts()
        if data:
            load_carts(conn, data)
    finally:
        conn.close()

def task_validate_ml_data():
    """Check if the required data (ml_cart_features table) is available."""
    from sqlalchemy import create_engine, inspect
    config = DBConfig()
    engine = create_engine(config.url, pool_pre_ping=True)
    inspector = inspect(engine)
    tables = inspector.get_table_names(schema='marts')
    
    if 'ml_cart_features' not in tables:
        raise ValueError("ml_cart_features table not found in marts schema!")
    
    engine.dispose()
    print("✓ Data validation passed. ml_cart_features table exists.")

def task_run_ml_training():
    """Run the ML training pipeline to generate product recommendations."""
    config = DBConfig()
    train(config)
    print("✓ ML model trained successfully and recommendations saved to database.")

# ── DAG definition ──────────────────────────────────────────

with DAG(
    dag_id="ecommerce_ingest_pipeline",
    description="Fetch API data, load to raw, and transform via dbt",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["ecommerce", "ingestion", "transformation"],
) as dag:

    # -- 1. Extraction Tasks (Your Code) --
    fetch_users = PythonOperator(
        task_id="fetch_and_load_users",
        python_callable=task_fetch_and_load_users,
    )

    fetch_products = PythonOperator(
        task_id="fetch_and_load_products",
        python_callable=task_fetch_and_load_products,
    )

    fetch_carts = PythonOperator(
        task_id="fetch_and_load_carts",
        python_callable=task_fetch_and_load_carts,
    )

    # -- 2. Transformation Tasks (Member 3's dbt Code) --
    
    # Builds the views and tables in the marts schema
    run_dbt_models = BashOperator(
        task_id="dbt_run_models",
        bash_command="cd /opt/airflow/ecommerce_dbt && dbt run --profiles-dir ."
    )

    # Tests the data for negatives, nulls, and duplicates
    run_dbt_tests = BashOperator(
        task_id="dbt_run_tests",
        bash_command="cd /opt/airflow/ecommerce_dbt && dbt test --profiles-dir ."
    )

    # -- 3. ML Pipeline Tasks --

    # Validate that ml_cart_features table exists
    validate_ml_data = PythonOperator(
        task_id="validate_ml_data",
        python_callable=task_validate_ml_data,
    )

    # Train the ML recommendation model
    train_ml_model = PythonOperator(
        task_id="train_ml_model",
        python_callable=task_run_ml_training,
    )

    # -- 4. The Execution Chain --
    
    # Users and products run in parallel.
    # Once BOTH finish, carts run.
    # Once carts finish successfully, dbt builds the tables.
    # Once the tables are built, dbt tests them.
    # Once tests pass, validate data and train the ML model.
    [fetch_users, fetch_products] >> fetch_carts >> run_dbt_models >> run_dbt_tests >> validate_ml_data >> train_ml_model
