-- this will allow us to connect to the database
-- this will format the information being printed in the console to make it easier.. try it without if you want!
\connect ladder  
\x on

-- 3.1 Select the title of all movies.
SELECT Title FROM Movies;

-- 3.2 Show all the distinct ratings in the database.
SELECT DISTINCT Rating FROM Movies;

-- 3.3  Show all unrated movies.
SELECT * FROM Movies WHERE Rating IS NULL;

-- 3.4 Select all movie theaters that are not currently showing a movie.
SELECT * FROM MovieTheaters WHERE Movie IS NULL;

-- 3.5 Select all data from all movie theaters 
-- and, additionally, the data from the movie that is being shown in the theater (if one is being shown).
SELECT * FROM MovieTheaters 
LEFT JOIN Movies ON MovieTheaters.Movie = Movies.Code;

-- 3.6 Select all data from all movies and, if that movie is being shown in a theater, show the data from the theater.
SELECT * FROM Movies 
LEFT JOIN MovieTheaters ON Movies.Code = MovieTheaters.Movie;
-- 3.7 Show the titles of movies not currently being shown in any theaters.
SELECT Title FROM Movies 
WHERE Code NOT IN (
    SELECT Movie FROM MovieTheaters WHERE Movie IS NOT NULL
);
-- 3.8 Add the unrated movie "One, Two, Three".
INSERT INTO Movies VALUES (9, 'One, Two, Three', NULL);
SELECT * FROM Movies;
-- 3.9 Set the rating of all unrated movies to "G".
UPDATE Movies SET Rating = 'G' WHERE Rating IS NULL;
SELECT * FROM Movies;
-- 3.10 Remove movie theaters projecting movies rated "NC-17".
DELETE FROM MovieTheaters 
WHERE Movie IN (SELECT Code FROM Movies WHERE Rating = 'NC-17');
SELECT * FROM MovieTheaters;

SELECT * FROM Movies;
SELECT * FROM MovieTheaters;