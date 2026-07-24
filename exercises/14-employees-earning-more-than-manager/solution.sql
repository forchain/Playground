-- Self-join employees: one alias as the employee, the other as their manager.
SELECT e.emp_name FROM employees AS e JOIN employees AS m ON m.emp_id = e.manager_id
-- Keep only rows where the employee's salary exceeds the manager's salary.
WHERE e.salary > m.salary ORDER BY e.emp_name;
