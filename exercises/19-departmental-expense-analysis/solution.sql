-- Report department name with both total and maximum single expense.
SELECT d.dept_name, SUM(x.amount) AS total_expenses, MAX(x.amount) AS max_individual_expense
-- Walk from departments to employees to their expense records.
FROM departments AS d JOIN employees AS e ON e.dept_id = d.dept_id
-- Connect expenses and collapse rows into one summary per department.
JOIN expenses AS x ON x.emp_id = e.emp_id GROUP BY d.dept_id, d.dept_name
-- Enforce both thresholds: department total > 50,000 and at least one expense >= 10,000.
HAVING SUM(x.amount) > 50000 AND MAX(x.amount) >= 10000
-- Show the highest spenders first, and break ties alphabetically.
ORDER BY total_expenses DESC, d.dept_name;
