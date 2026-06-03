\connect ecommerce_db

CREATE SCHEMA IF NOT EXISTS raw;

CREATE TABLE IF NOT EXISTS raw.products (
    product_id   INT PRIMARY KEY,
    title        TEXT,
    category     TEXT,
    price        NUMERIC,
    brand        TEXT,
    rating       NUMERIC,
    stock_level  INT
);

CREATE TABLE IF NOT EXISTS raw.users (
    user_id     INT PRIMARY KEY,
    first_name  TEXT,
    last_name   TEXT,
    age         INT,
    gender      TEXT,
    city        TEXT,
    state       TEXT
);

CREATE TABLE IF NOT EXISTS raw.carts (
    cart_id             INT PRIMARY KEY,
    user_id             INT,
    total_items         INT,
    total_amount        NUMERIC,
    discounted_amount   NUMERIC
);

CREATE TABLE IF NOT EXISTS raw.cart_items (
    cart_id     INT,
    product_id  INT,
    unit_price  NUMERIC,
    quantity    INT,
    PRIMARY KEY (cart_id, product_id)
);

-- Give admin access to the schema folder
GRANT ALL PRIVILEGES ON SCHEMA raw TO admin;

-- Give admin access to all the tables inside that folder
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA raw TO admin;

CREATE SCHEMA IF NOT EXISTS marts;
GRANT ALL PRIVILEGES ON SCHEMA marts TO admin;
ALTER SCHEMA marts OWNER TO admin;