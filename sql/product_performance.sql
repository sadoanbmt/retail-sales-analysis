SELECT
    product,
    category,
    COUNT(*) AS transactions,
    SUM(quantity) AS units_sold,
    ROUND(SUM(quantity * unit_price * (1 - discount_pct)), 2) AS net_sales
FROM sales
GROUP BY product, category
ORDER BY net_sales DESC, product;
