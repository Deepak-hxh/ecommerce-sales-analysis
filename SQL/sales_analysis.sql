
-- =========================================
-- E-COMMERCE SALES ANALYSIS
-- SQL Business Analysis
-- =========================================

-- 1. Total Revenue
SELECT
    SUM(sales) AS total_revenue
FROM sales_data;


-- 2. Total Profit
SELECT
    SUM(profit) AS total_profit
FROM sales_data;


-- 3. Total Orders
SELECT
    COUNT(DISTINCT order_id) AS total_orders
FROM sales_data;


-- 4. Top 5 Products by Revenue
SELECT
    product,
    SUM(sales) AS total_revenue
FROM sales_data
GROUP BY product
ORDER BY total_revenue DESC
LIMIT 5;


-- 5. Revenue by Region
SELECT
    region,
    SUM(sales) AS total_revenue
FROM sales_data
GROUP BY region
ORDER BY total_revenue DESC;


-- 6. Monthly Revenue Trends
SELECT
    DATE_FORMAT(order_date, '%Y-%m') AS month,
    SUM(sales) AS monthly_revenue
FROM sales_data
GROUP BY month
ORDER BY month;


-- 7. Profit Margin by Product
SELECT
    product,
    SUM(profit) AS total_profit,
    SUM(sales) AS total_revenue,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin_percentage
FROM sales_data
GROUP BY product
ORDER BY profit_margin_percentage DESC;


-- 8. Top 10 Customers by Revenue
SELECT
    customer_id,
    SUM(sales) AS total_revenue
FROM sales_data
GROUP BY customer_id
ORDER BY total_revenue DESC
LIMIT 10;
