-- Join orders with customers so the result can show the customer's name.
SELECT c.name FROM customers AS c JOIN orders AS o ON o.customer_id = c.id
-- Aggregate per customer and include id in GROUP BY to satisfy SQL semantics and break ties.
GROUP BY c.id, c.name ORDER BY COUNT(*) DESC, c.id LIMIT 1;
