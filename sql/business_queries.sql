-- =====================================================
-- Retail Sales & Inventory Business Queries
-- =====================================================

-- 1. Total sales records
SELECT
    COUNT(*) AS total_sales_rows
FROM fact_sales;


-- 2. Total inventory records
SELECT
    COUNT(*) AS total_inventory_rows
FROM fact_inventory;


-- 3. Overall business performance
SELECT
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(cost), 2) AS total_cost,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND((SUM(profit) / SUM(revenue)) * 100, 2) AS profit_margin_percentage
FROM fact_sales;


-- 4. Top 10 products by revenue
SELECT
    p.product_name,
    p.product_category,
    SUM(f.units) AS total_units_sold,
    ROUND(SUM(f.revenue), 2) AS total_revenue,
    ROUND(SUM(f.profit), 2) AS total_profit
FROM fact_sales f
JOIN dim_product p
    ON f.product_id = p.product_id
GROUP BY
    p.product_name,
    p.product_category
ORDER BY total_revenue DESC
LIMIT 10;


-- 5. Store performance by revenue
SELECT
    s.store_name,
    s.store_city,
    s.store_location,
    SUM(f.units) AS total_units_sold,
    ROUND(SUM(f.revenue), 2) AS total_revenue,
    ROUND(SUM(f.profit), 2) AS total_profit
FROM fact_sales f
JOIN dim_store s
    ON f.store_id = s.store_id
GROUP BY
    s.store_name,
    s.store_city,
    s.store_location
ORDER BY total_revenue DESC;


-- 6. Monthly revenue trend
SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(SUM(f.revenue), 2) AS total_revenue,
    ROUND(SUM(f.profit), 2) AS total_profit
FROM fact_sales f
JOIN dim_date d
    ON f.date = d.date
GROUP BY
    d.year,
    d.month,
    d.month_name
ORDER BY
    d.year,
    d.month;


-- 7. Revenue by product category
SELECT
    p.product_category,
    SUM(f.units) AS total_units_sold,
    ROUND(SUM(f.revenue), 2) AS total_revenue,
    ROUND(SUM(f.profit), 2) AS total_profit
FROM fact_sales f
JOIN dim_product p
    ON f.product_id = p.product_id
GROUP BY
    p.product_category
ORDER BY total_revenue DESC;


-- 8. Out-of-stock products
SELECT
    s.store_name,
    s.store_city,
    p.product_name,
    p.product_category,
    i.stock_on_hand
FROM fact_inventory i
JOIN dim_store s
    ON i.store_id = s.store_id
JOIN dim_product p
    ON i.product_id = p.product_id
WHERE i.stock_on_hand = 0
ORDER BY
    s.store_name,
    p.product_name;


-- 9. Inventory value by store
SELECT
    s.store_name,
    s.store_city,
    ROUND(SUM(i.inventory_cost_value), 2) AS total_inventory_cost_value,
    ROUND(SUM(i.inventory_retail_value), 2) AS total_inventory_retail_value
FROM fact_inventory i
JOIN dim_store s
    ON i.store_id = s.store_id
GROUP BY
    s.store_name,
    s.store_city
ORDER BY total_inventory_retail_value DESC;


-- 10. Low stock products
SELECT
    s.store_name,
    s.store_city,
    p.product_name,
    p.product_category,
    i.stock_on_hand
FROM fact_inventory i
JOIN dim_store s
    ON i.store_id = s.store_id
JOIN dim_product p
    ON i.product_id = p.product_id
WHERE i.stock_on_hand <= 5
ORDER BY
    i.stock_on_hand ASC,
    s.store_name;