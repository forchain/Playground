-- Return the product name alongside its discounted revenue.
SELECT p.product_name,
-- Cast to integer because the task asks for an integer revenue figure and avoids floating-point result.
CAST(SUM(s.quantity * p.price * (100 - d.discount_percentage) / 100.0) AS INTEGER) AS total_revenue
-- Link products to their sales records.
FROM products AS p JOIN sales AS s ON s.product_id = p.product_id
-- Restrict to sales that occurred inside an applicable discount window for that product.
JOIN discounts AS d ON d.product_id = p.product_id AND s.sale_date BETWEEN d.start_date AND d.end_date
-- Keep only deep-discount periods and aggregate revenue per product.
WHERE d.discount_percentage >= 20 GROUP BY p.product_id, p.product_name
-- Filter to products whose total discounted revenue exceeded $50,000.
HAVING SUM(s.quantity * p.price * (100 - d.discount_percentage) / 100.0) > 50000
-- Rank by revenue descending, then name ascending.
ORDER BY total_revenue DESC, p.product_name;
