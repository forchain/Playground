-- Query 1: produce the alphabetized list of book titles.
-- Query 2: produce the alphabetized list of authors.
-- The two statements are independent because the task explicitly asks for two separate result sets.
SELECT title FROM books ORDER BY title;

SELECT author FROM books ORDER BY author;
