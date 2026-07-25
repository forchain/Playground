-- Assign a unique row number inside each department so we can keep exactly the top 2 per department.
WITH ranked AS (
  SELECT d.dept_name, e.emp_name, e.performance_score,
  -- Partition by department and break ties alphabetically to make the top-2 selection deterministic.
  ROW_NUMBER() OVER (PARTITION BY d.dept_id ORDER BY e.performance_score DESC, e.emp_name) AS rn
  FROM departments AS d JOIN employees AS e ON e.dept_id = d.dept_id
)
SELECT dept_name, emp_name, performance_score FROM ranked WHERE rn <= 2
-- Reorder the surviving rows for the required output presentation.
ORDER BY dept_name, performance_score DESC, emp_name;
