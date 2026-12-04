-- PostgreSQL examples. Table assumed: retail_orders.
-- Delivered revenue by month
SELECT DATE_TRUNC('month', order_date)::date AS month,
       SUM(order_amount) FILTER (WHERE status = 'Delivered') AS delivered_revenue
FROM retail_orders
GROUP BY 1 ORDER BY 1;

-- Order status mix
SELECT status, COUNT(*) AS orders,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS order_share_pct
FROM retail_orders GROUP BY status ORDER BY orders DESC;

-- Customer-level purchase summary
SELECT customer_id, COUNT(*) AS order_count,
       SUM(order_amount) FILTER (WHERE status = 'Delivered') AS delivered_revenue,
       MAX(order_date) AS last_order_date
FROM retail_orders GROUP BY customer_id
ORDER BY delivered_revenue DESC NULLS LAST;
