-- Attach the annual budget to every expense row via the department key.
SELECT d.dept_name, SUM(e.amount) AS total_expenses,
-- Derive overspend from the same aggregate so the value matches the filter.
SUM(e.amount) - d.annual_budget AS overspend
FROM departments AS d JOIN expenses AS e ON e.dept_id = d.dept_id
-- Aggregate per department and immediately filter out departments that stayed within budget.
GROUP BY d.dept_id, d.dept_name, d.annual_budget HAVING SUM(e.amount) > d.annual_budget
-- Show the largest overspenders first, and alphabetize departments with the same overspend.
ORDER BY overspend DESC, d.dept_name;
