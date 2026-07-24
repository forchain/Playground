-- Use SUM(amount) because the task asks for the total monetary value, not the row count.
-- Filter both transaction type and date in WHERE so only relevant rows participate in the aggregation.
-- No joins are needed: the required columns are all in the transactions table.
SELECT SUM(amount) FROM transactions WHERE transaction_type = 'Credit' AND date = '2017-05-27';
