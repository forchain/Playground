-- Aggregate each employee's performance records into totals.
WITH totals AS (
  -- Keep identifying columns so we can report department and employee name later.
  SELECT e.emp_id, e.emp_name, e.department, SUM(p.score) AS total_score, SUM(p.hours_worked) AS total_hours
  -- Link performance rows to their employee.
  FROM employees AS e JOIN performance AS p ON p.emp_id = e.emp_id
  -- One summary row per employee.
  GROUP BY e.emp_id, e.emp_name, e.department
), ranked AS (
  -- Assign a deterministic rank within each department using the required tie-breakers.
  SELECT *, ROW_NUMBER() OVER (PARTITION BY department ORDER BY total_score DESC, total_hours DESC, emp_name) AS rn FROM totals
)
-- Keep only the top-ranked employee per department and sort by department name.
SELECT department, emp_name, total_score, total_hours FROM ranked WHERE rn = 1 ORDER BY department;
