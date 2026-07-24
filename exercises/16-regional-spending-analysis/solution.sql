-- Aggregate each user's transactions to compute their regional spending totals.
SELECT u.region, u.user_name, SUM(t.amount) AS total_spending,
-- Track the most recent transaction date per user for the output column.
MAX(t.transaction_date) AS last_transaction_date
FROM users AS u JOIN transactions AS t ON t.user_id = u.user_id
-- Group by user (and region, since region is part of the report) so aggregates are per-user.
GROUP BY u.user_id, u.region, u.user_name HAVING SUM(t.amount) > 10000
-- Order by region alphabetically, then by spending and date both descending.
ORDER BY u.region, total_spending DESC, last_transaction_date DESC;
