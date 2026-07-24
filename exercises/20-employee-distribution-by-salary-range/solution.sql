-- Output the department and its salary-range headcounts.
SELECT d.dept_name, COUNT(e.emp_id) AS total_employees,
-- Count employees whose salary falls in the middle bracket [40000, 60000].
SUM(CASE WHEN e.salary BETWEEN 40000 AND 60000 THEN 1 ELSE 0 END) AS mid_salary_employees,
-- Count employees whose salary exceeds the middle bracket.
SUM(CASE WHEN e.salary > 60000 THEN 1 ELSE 0 END) AS high_salary_employees
FROM departments AS d JOIN employees AS e ON e.dept_id = d.dept_id
-- Collapse to one row per department.
GROUP BY d.dept_id, d.dept_name
-- Keep departments with at least two mid- or high-salary employees, then sort by name.
HAVING SUM(CASE WHEN e.salary >= 40000 THEN 1 ELSE 0 END) >= 2 ORDER BY d.dept_name;
