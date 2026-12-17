-- Select our e-commerce database
USE amazon_india_analytics;

-- Count total imported records
SELECT COUNT(*) AS total_records
FROM fact_sales;

-- Calculate total recorded sales
SELECT SUM(amount) AS total_sales
FROM fact_sales;