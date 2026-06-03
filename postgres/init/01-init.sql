-- ============================================================
-- Ecommerce project database
-- ============================================================
CREATE USER admin WITH PASSWORD 'admin123';
CREATE DATABASE ecommerce_db;
GRANT ALL PRIVILEGES ON DATABASE ecommerce_db TO admin;
ALTER DATABASE ecommerce_db OWNER TO admin;