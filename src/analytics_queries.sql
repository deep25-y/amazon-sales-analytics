-- SQL Queries for Analyzing Product Sales Trends, Customer Behavior, and Revenue Insights

-- 1. Analyze Product Sales Trends
SELECT 
    product_id, 
    SUM(sales_amount) AS total_sales,
    COUNT(*) AS total_transactions,
    DATE_FORMAT(sale_date, '%Y-%m') AS sale_month 
FROM 
    sales
GROUP BY 
    product_id, sale_month
ORDER BY 
    sale_month DESC;

-- 2. Analyze Customer Behavior
SELECT 
    customer_id,
    COUNT(*) AS total_orders,
    SUM(sales_amount) AS total_spent,
    AVG(sales_amount) AS average_order_value
FROM 
    sales
GROUP BY 
    customer_id
ORDER BY 
    total_orders DESC;

-- 3. Revenue Insights
SELECT 
    DATE_FORMAT(sale_date, '%Y-%m') AS month,
    SUM(sales_amount) AS monthly_revenue 
FROM 
    sales
GROUP BY 
    month
ORDER BY 
    month DESC;