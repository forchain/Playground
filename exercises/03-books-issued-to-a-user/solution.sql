-- Count rows because the task asks for the number of issued books, not their details.
-- Join users to translate the user_id filter into the human-readable name.
-- Filter by name before counting to ensure only Willian Mathew's issues are included.
SELECT COUNT(*) FROM books_issued AS bi
JOIN users AS u ON u.user_id = bi.user_id
WHERE u.name = 'Willian Mathew';
