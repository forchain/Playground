-- Join city so we can filter accounts by the human-readable city name New York.
-- Join transactions so we can count how many Credit rows belong to each account.
-- Apply all row-level filters in WHERE before grouping to shrink the working set.
-- Group by account_id (and account_name for SQL compatibility) so COUNT(*) measures credits per account.
-- Use HAVING to keep only accounts whose credit count exceeds the required threshold.
-- Order by account_id to produce the requested deterministic sequence.
SELECT a.account_name FROM accounts AS a
JOIN city AS c ON c.city_id = a.city_id
JOIN transactions AS t ON t.account_id = a.account_id
WHERE a.account_type = 'Savings' AND c.name = 'New York' AND t.transaction_type = 'Credit'
GROUP BY a.account_id, a.account_name HAVING COUNT(*) > 1 ORDER BY a.account_id;
