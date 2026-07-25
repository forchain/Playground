-- Select the human-readable name and the order amount for each order.
-- Join customers to orders so we can output names instead of raw customer IDs.
-- Restrict the date to the half-open interval [2023-01-01, 2024-01-01) to match the year 2023 without using YEAR().
-- Sort by customer name first, then by order total for ties within the same customer.
SELECT c.customer_name, o.order_total
FROM customers AS c JOIN orders AS o ON o.customer_id = c.customer_id
WHERE o.order_date >= '2023-01-01' AND o.order_date < '2024-01-01'
ORDER BY c.customer_name, o.order_total;
