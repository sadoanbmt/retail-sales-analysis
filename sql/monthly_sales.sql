SELECT
    strftime('%Y-%m', sale_date) AS month,
    COUNT(*) AS transactions,
    SUM(quantity) AS units_sold,
    ROUND(SUM(quantity * unit_price * (1 - discount_pct)), 2) AS net_sales
FROM sales
GROUP BY month
ORDER BY month;
