-- Join students with their courses so grades and enrollment counts are available.
SELECT s.student_name FROM students AS s JOIN courses AS c ON c.student_id = s.student_id
-- Group per student and keep only those with more than one course and no grade below 80.
GROUP BY s.student_id, s.student_name HAVING COUNT(*) > 1 AND MIN(c.grade) >= 80
-- Sort alphabetically by student name.
ORDER BY s.student_name;
