-- ADVANCED / JOIN QUERIES
-- For all of these queries, you SHOULD NOT use an id # in a WHERE clause
\connect library
\x on     

-- Find all fields (book and author related) for all books written by George R.R. Martin.
SELECT * FROM books
JOIN authors ON books.author_id = authors.id
WHERE authors.name = 'George R.R. Martin';

-- Find all fields (book and author related) for all books written by Milan Kundera.
SELECT * FROM books
JOIN authors ON books.author_id = authors.id
WHERE authors.name = 'Milan Kundera';

-- Find all books written by an author from China or the UK.
SELECT * FROM books
JOIN authors ON books.author_id = authors.id
WHERE authors.nationality IN ('China', 'United Kingdom');

-- Find out how many books Albert Camus wrote.
SELECT authors.name AS author, COUNT(books.id) AS camus_books
FROM authors
JOIN books ON books.author_id = authors.id
WHERE authors.name = 'Albert Camus'
GROUP BY authors.name;


-- Find out how many books were written by US authors.
SELECT COUNT(*) AS US_authors_books FROM books
JOIN authors ON books.author_id = authors.id
WHERE authors.nationality = 'United States of America';

-- Find all books written after 1930 by authors from Argentina.
SELECT * FROM books
JOIN authors ON books.author_id = authors.id
WHERE authors.nationality = 'Argentina' AND books.publication_date > 1930;

-- Find all books written before 1980 by authors not from the US.
SELECT * FROM books
JOIN authors ON books.author_id = authors.id
WHERE authors.nationality != 'United States of America' AND books.publication_date < 1980;

-- Find all authors whose names start with 'J'.
SELECT * FROM authors WHERE name ILIKE 'J%';

-- Find all books whose titles contain 'the'.
SELECT * FROM books WHERE title ILIKE '%the%';

-- Find all authors who have written books with that start with the letter 'N'.
SELECT DISTINCT authors.* FROM authors
JOIN books ON authors.id = books.author_id
WHERE books.title ILIKE 'N%';
