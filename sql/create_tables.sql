DROP TABLE IF EXISTS fact_sales;
DROP TABLE IF EXISTS fact_inventory;
DROP TABLE IF EXISTS dim_product;
DROP TABLE IF EXISTS dim_store;
DROP TABLE IF EXISTS dim_date;

CREATE TABLE dim_product (
    product_id INTEGER PRIMARY KEY,
    product_name VARCHAR(255),
    product_category VARCHAR(100),
    product_cost NUMERIC(10, 2),
    product_price NUMERIC(10, 2)
);

CREATE TABLE dim_store (
    store_id INTEGER PRIMARY KEY,
    store_name VARCHAR(255),
    store_city VARCHAR(100),
    store_location VARCHAR(100),
    store_open_date DATE
);

CREATE TABLE dim_date (
    date DATE PRIMARY KEY,
    year INTEGER,
    month INTEGER,
    day INTEGER,
    day_name VARCHAR(20),
    quarter INTEGER,
    month_name VARCHAR(20)
);

CREATE TABLE fact_sales (
    sale_id INTEGER PRIMARY KEY,
    date DATE REFERENCES dim_date(date),
    store_id INTEGER REFERENCES dim_store(store_id),
    product_id INTEGER REFERENCES dim_product(product_id),
    units INTEGER,
    product_cost NUMERIC(10, 2),
    product_price NUMERIC(10, 2),
    revenue NUMERIC(12, 2),
    cost NUMERIC(12, 2),
    profit NUMERIC(12, 2)
);

CREATE TABLE fact_inventory (
    store_id INTEGER REFERENCES dim_store(store_id),
    product_id INTEGER REFERENCES dim_product(product_id),
    stock_on_hand INTEGER,
    product_cost NUMERIC(10, 2),
    product_price NUMERIC(10, 2),
    inventory_cost_value NUMERIC(12, 2),
    inventory_retail_value NUMERIC(12, 2),
    PRIMARY KEY (store_id, product_id)
);