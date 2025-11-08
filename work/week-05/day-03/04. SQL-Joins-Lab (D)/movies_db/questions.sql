<<<<<<< HEAD
\connect movies_lab_db;
=======
\connect movies_joins_lab;
>>>>>>> 7477b209340d14bf33ce1f92b174f70ffced32f9

-- Test query!!
SELECT * FROM users;

-- 1. List all the movie titles and their corresponding directors.
SELECT 
    movies.title, 
    directors.name AS director_name
FROM movies
JOIN directors ON movies.director_id = directors.director_id;


-- 2. Select the movie title and user name for all of the "favorites" represented by the `users_movies` table.
SELECT 
    users.name AS user_name,
    movies.title AS movie_title
FROM users_movies
JOIN users ON users_movies.user_id = users.user_id
JOIN movies ON users_movies.movie_id = movies.movie_id;


-- 3. List the movies with the number of favorites they have.
SELECT 
    movies.title,
    COUNT(users_movies.user_id) AS favorites_count
FROM movies
LEFT JOIN users_movies ON movies.movie_id = users_movies.movie_id
GROUP BY movies.movie_id, movies.title
ORDER BY favorites_count DESC;


-- 4. List the names of directors along with the number of favorites that exist for all of the movies they've made, ordered by number of favorites descending.
SELECT 
    directors.name AS director_name,
    COUNT(users_movies.user_id) AS total_favorites
FROM directors
LEFT JOIN movies ON directors.director_id = movies.director_id
LEFT JOIN users_movies ON movies.movie_id = users_movies.movie_id
GROUP BY directors.director_id, directors.name
ORDER BY total_favorites DESC;


-- 5. List the user name, director name and favorite count of all of the user/director combinations (based on the `users_movies` table).
SELECT 
    users.name AS user_name,
    directors.name AS director_name,
    COUNT(users_movies.user_id) AS favorites_count
FROM users_movies
JOIN users ON users_movies.user_id = users.user_id
JOIN movies ON users_movies.movie_id = movies.movie_id
JOIN directors ON movies.director_id = directors.director_id
GROUP BY users.user_id, users.name, directors.director_id, directors.name
ORDER BY favorites_count DESC; 

