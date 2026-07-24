-- Join books with their authors so we can filter and sort by author-name attributes.
SELECT b.title FROM books AS b JOIN authors AS a ON a.author_id = b.author_id
-- Keep only modern books authored by someone whose name ends with the letter 'a'.
WHERE b.year_published > 2000 AND a.author_name LIKE '%a'
-- Order first by author name, then by book title, both ascending.
ORDER BY a.author_name, b.title;
