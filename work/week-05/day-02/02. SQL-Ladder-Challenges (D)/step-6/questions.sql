-- this will allow us to connect to the database
-- this will format the information being printed in the console to make it easier.. try it without if you want!
\connect ladder  
\x on 

-- 6.1 List all the scientists' names, their projects' names,
-- and the hours worked by that scientist on each project,
SELECT Scientists.Name, Projects.Name, Projects.Hours
FROM AssignedTo
JOIN Scientists ON AssignedTo.Scientist = Scientists.SSN
JOIN Projects ON AssignedTo.Project = Projects.Code
ORDER BY Projects.Name, Scientists.Name;



-- in alphabetical order of project name, then scientist name.
-- 6.2 Select the project names which are not assigned yet
SELECT Name FROM Projects
WHERE Code NOT IN (SELECT Project FROM AssignedTo);