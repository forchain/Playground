-- Preserve every book, even if it has no matching issuance record.
SELECT b.book_name FROM books AS b LEFT JOIN books_issued AS bi ON bi.book_id = b.book_id
-- A NULL foreign key in the issuance side means the book was never issued.
WHERE bi.book_id IS NULL ORDER BY b.book_id;
