-- Return department name plus its travel, total, and diversity metrics.
SELECT d.dept_name,
-- Compute travel spending while leaving non-travel rows as zero so the total stays correct.
SUM(CASE WHEN e.expense_type = 'Travel' THEN e.amount ELSE 0 END) AS travel_expenses,
-- Compute overall spending and the number of distinct expense categories.
SUM(e.amount) AS total_expenses, COUNT(DISTINCT e.expense_type) AS distinct_expense_types
FROM departments AS d JOIN expenses AS e ON e.dept_id = d.dept_id
-- Summarize each department in a single row.
GROUP BY d.dept_id, d.dept_name
-- Require travel to be at least half of all spending (integer form avoids floating-point comparison).
HAVING 2 * SUM(CASE WHEN e.expense_type = 'Travel' THEN e.amount ELSE 0 END) >= SUM(e.amount)
-- Also require at least two different expense types.
AND COUNT(DISTINCT e.expense_type) >= 2
-- Rank by diversity descending, then department name.
ORDER BY distinct_expense_types DESC, d.dept_name;
