# load_to_postgres.py
import psycopg2
import os

def connect_to_db():
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=os.getenv("DB_PORT", "5432"),
            dbname=os.getenv("DB_NAME", "ecommerce_db"),
            user=os.getenv("DB_USER", "admin"),
            password=os.getenv("DB_PASSWORD")
        )
        print("✅ Connected to PostgreSQL.")
        return conn
    except psycopg2.OperationalError as e:
        print(f"❌ Could not connect to database: {e}")
        raise

def load_products(conn, products_data):
    cursor = conn.cursor()
    try:
        rows = [
            (p['id'], p['title'], p.get('category', 'Unknown'), 
            p['price'], p.get('brand', 'Unknown'), p['rating'], p['stock'])
            for p in products_data
        ]

        cursor.executemany("""
            INSERT INTO raw.products (product_id, title, category, price, brand, rating, stock_level)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (product_id) DO NOTHING;
        """, rows)
        conn.commit()
        print(f"✅ Loaded {len(products_data)} products.")

    except Exception as e:
        conn.rollback()  # Undo everything if anything failed
        print(f"❌ Failed to load products, rolling back: {e}")
        raise  # Re-raise so the caller knows it failed
    finally:
        cursor.close()

def load_users(conn, users_data):
    print(f"📦 Loading {len(users_data)} users...")
    cursor = conn.cursor()
    try:
        rows = [
            (
                u['id'],
                u['firstName'],
                u['lastName'],
                u['age'],
                u['gender'],
                u.get('address', {}).get('city', 'Unknown'),
                u.get('address', {}).get('state', 'Unknown')
            )
            for u in users_data
        ]
        cursor.executemany("""
            INSERT INTO raw.users (user_id, first_name, last_name, age, gender, city, state)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (user_id) DO NOTHING;
        """, rows)
        conn.commit()
        print(f"✅ Loaded {len(users_data)} users.")
    except Exception as e:
        conn.rollback()
        print(f"❌ Failed to load users, rolling back: {e}")
        raise
    finally:
        cursor.close()


def load_carts(conn, carts_data):
    """Parses cart data and flattens the nested products list."""
    print(f"📦 Loading {len(carts_data)} carts to database...")
    cursor = conn.cursor()

    try:
        # --- Parent rows ---
        cart_rows = [
            (
                c['id'],
                c['userId'],
                c['totalQuantity'],
                c['total'],
                c['discountedTotal']
            )
            for c in carts_data
        ]
        cursor.executemany("""
            INSERT INTO raw.carts (cart_id, user_id, total_items, total_amount, discounted_amount)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (cart_id) DO NOTHING;
        """, cart_rows)

        # --- Child rows (flatten nested products) ---
        item_rows = [
            (
                c['id'],
                item['id'],
                item['price'],
                item['quantity']
            )
            for c in carts_data
            for item in c['products']   # flat nested loop — same logic, no for-loop needed
        ]
        cursor.executemany("""
            INSERT INTO raw.cart_items (cart_id, product_id, unit_price, quantity)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (cart_id, product_id) DO NOTHING;
        """, item_rows)

        conn.commit()
        print(f"✅ Loaded {len(cart_rows)} carts and {len(item_rows)} cart items.")
    except Exception as e:
        conn.rollback()
        print(f"❌ Failed to load carts, rolling back: {e}")
        raise
    finally:
        cursor.close()

if __name__ == "__main__":
    # 1. You would import and call your fetch functions here
    # from fetch_carts import fetch_all_carts
    # carts_data = fetch_all_carts()
    
    # Dummy data for testing the flattening logic
    carts_data = [{
        "id": 1, "userId": 1, "totalQuantity": 2, "total": 4029.98, "discountedTotal": 4000.00,
        "products": [
            {"id": 162, "price": 29.99, "quantity": 1},
            {"id": 113, "price": 3999.99, "quantity": 1}
        ]
    }]

    # 2. Connect and load
    db_connection = connect_to_db()
    load_carts(db_connection, carts_data)
    db_connection.close()