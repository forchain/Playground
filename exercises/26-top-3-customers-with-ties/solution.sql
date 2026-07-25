-- Aggregate each customer's orders before ranking, so each customer appears exactly once.
WITH totals AS (
  SELECT customer_id, SUM(order_amount) AS total_amount FROM orders GROUP BY customer_id
), ranked AS (
  -- Use RANK() so tied customers share the same rank and all ties within the top 3 are kept.
  SELECT *, RANK() OVER (ORDER BY total_amount DESC) AS spending_rank FROM totals
)
SELECT customer_id, total_amount FROM ranked WHERE spending_rank <= 3
-- Final ordering must match the ranking order and break ties by customer_id.
ORDER BY total_amount DESC, customer_id;
