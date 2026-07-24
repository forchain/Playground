-- Aggregate amount with SUM because the question asks for a total, not a list.
-- Use BETWEEN to concisely express the inclusive date range in a single predicate.
-- Only the transactions table is required, city and accounts are not part of the question.
SELECT SUM(amount) FROM transactions WHERE date BETWEEN '2017-05-01' AND '2017-05-31';
