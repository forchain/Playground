-- Join books to books_issued so we can return book names while filtering by issue dates.
-- Restrict the issue date to the requested inclusive range.
-- Use DISTINCT because the same book may be issued multiple times within the range.
-- Order by book_id to satisfy the required deterministic ordering.
SELECT DISTINCT b.book_name FROM books AS b JOIN books_issued AS bi ON bi.book_id = b.book_id
WHERE bi.date_of_issue BETWEEN '2017-02-01' AND '2022-02-28' ORDER BY b.book_id;
