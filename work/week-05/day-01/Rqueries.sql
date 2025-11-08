\connect music 


SELECT * FROM bands
LIMIT 2;

SELECT * FROM bands
WHERE name = 'The Beatles';

--echo "Hello World"
SELECT * FROM bands;

UPDATE bands
SET genre = 'Rock'
WHERE id = 1;


SELECT * FROM bands;

DELETE FROM bands
WHERE name = 'The who';

SELECT * FROM bands;

DELETE FROM bands
WHERE id = 2;
SELECT * FROM bands;
