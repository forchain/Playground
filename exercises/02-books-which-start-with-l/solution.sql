-- Return only the book title because the task asks for names, not IDs.
-- Use LIKE with a trailing wildcard to efficiently express the "starts with L" predicate.
-- Order by book_id to satisfy the required output sequence.
SELECT book_name FROM books WHERE book_name LIKE 'L%' ORDER BY book_id;
