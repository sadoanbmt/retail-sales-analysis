-- Project: Retail Sales Analysis
-- Purpose: Analyze sales performance and business trends.
-- Note: Adapt table and column names to the selected dataset.

-- 1. Inspect the dataset
-- SELECT *
-- FROM retail_sales
-- LIMIT 10;

-- 2. Check the number of records
-- SELECT COUNT(*) AS total_records
-- FROM retail_sales;

-- 3. Check sales by product category
-- SELECT
--     category,
--     SUM(quantity * unit_price) AS total_sales
-- FROM retail_sales
-- GROUP BY category
-- ORDER BY total_sales DESC;

-- TODO:
-- Add data quality checks.
-- Calculate monthly revenue.
-- Identify top-performing products.
-- Analyze sales trends using window functions.
