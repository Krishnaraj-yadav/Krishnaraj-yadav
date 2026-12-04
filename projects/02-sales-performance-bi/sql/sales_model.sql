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
SELECT region, SUM(quantity * unit_price) AS net_sales,
       SUM(quantity * (unit_price-unit_cost)) AS gross_profit
FROM sales GROUP BY region ORDER BY net_sales DESC;
