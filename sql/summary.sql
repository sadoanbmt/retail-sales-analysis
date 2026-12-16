SELECT
    COUNT(*) AS transactions,
    SUM(quantity) AS units_sold,
    ROUND(SUM(quantity * unit_price * (1 - discount_pct)), 2) AS net_sales,
    ROUND(AVG(quantity * unit_price * (1 - discount_pct)), 2) AS average_transaction_value
FROM sales;
