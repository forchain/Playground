-- Filter employees first so that only rows above the salary threshold participate in aggregation.
SELECT d.dept_name, MAX(e.salary) AS max_salary
-- Join departments so the result can show the human-readable department name.
FROM departments AS d JOIN employees AS e ON e.dept_id = d.dept_id WHERE e.salary > 50000
-- Group by both department id and name so each department collapses to one output row.
GROUP BY d.dept_id, d.dept_name HAVING COUNT(*) >= 2 ORDER BY max_salary;
