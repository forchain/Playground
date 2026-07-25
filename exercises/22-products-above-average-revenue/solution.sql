-- Compute per-product revenue first so the average can be calculated over products, not orders.
WITH revenue AS (
  -- Carry product id and name through so the final select can return the name.
  SELECT p.product_id, p.product_name, SUM(o.quantity * p.price) AS total_revenue
  -- Match each order line to the product's price.
  FROM products AS p JOIN orders AS o ON o.product_id = p.product_id
  -- Produce exactly one revenue row per product.
  GROUP BY p.product_id, p.product_name
)
-- Keep products whose revenue beats the average product revenue.
SELECT product_name FROM revenue WHERE total_revenue > (SELECT AVG(total_revenue) FROM revenue)
-- Return names in alphabetical order.
ORDER BY product_name;
