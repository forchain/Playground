-- Start from the issuance fact table so every issued book is represented.
SELECT b.book_name, u.name FROM books_issued AS bi
-- Bring in book titles and user names via foreign keys.
JOIN books AS b ON b.book_id = bi.book_id JOIN users AS u ON u.user_id = bi.user_id
-- Order by borrower first, then by issue id to keep each user's rows stable.
ORDER BY u.user_id, bi.issue_id;
