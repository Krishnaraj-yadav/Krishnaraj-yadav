-- PostgreSQL starter schema for the synthetic sales dataset.
CREATE TABLE sales (
    order_id VARCHAR(20) PRIMARY KEY,
    order_date DATE NOT NULL,
    region VARCHAR(30) NOT NULL,
    category VARCHAR(40) NOT NULL,
    product VARCHAR(80) NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(12,2) NOT NULL CHECK (unit_price >= 0),
    unit_cost NUMERIC(12,2) NOT NULL CHECK (unit_cost >= 0)
);

-- Load sales_sample.csv into this table using your SQL client's CSV import.
-- Revenue and profit are line-level calculations; this dataset has one row per order.

-- 1. Executive KPIs
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS units_sold,
    SUM(quantity * unit_price) AS net_sales,
    SUM(quantity * (unit_price - unit_cost)) AS gross_profit,
    ROUND(
        SUM(quantity * (unit_price - unit_cost)) / NULLIF(SUM(quantity * unit_price), 0) * 100,
        2
    ) AS gross_margin_pct
FROM sales;

-- 2. Monthly sales trend
SELECT
    DATE_TRUNC('month', order_date)::date AS sales_month,
    SUM(quantity * unit_price) AS net_sales,
    COUNT(DISTINCT order_id) AS total_orders
FROM sales
GROUP BY 1
ORDER BY 1;

-- 3. Regional and category performance
SELECT
    region,
    category,
    SUM(quantity * unit_price) AS net_sales,
    SUM(quantity * (unit_price - unit_cost)) AS gross_profit
FROM sales
GROUP BY region, category
ORDER BY net_sales DESC;

-- 4. Product profitability
SELECT
    product,
    SUM(quantity) AS units_sold,
    SUM(quantity * unit_price) AS net_sales,
    SUM(quantity * (unit_price - unit_cost)) AS gross_profit
FROM sales
GROUP BY product
ORDER BY gross_profit DESC;

-- 5. Data-quality checks: each query should return zero rows / zero counts.
SELECT order_id, COUNT(*) AS row_count
FROM sales
GROUP BY order_id
HAVING COUNT(*) > 1;

SELECT *
FROM sales
WHERE quantity <= 0
   OR unit_price < 0
   OR unit_cost < 0
   OR order_date IS NULL;
