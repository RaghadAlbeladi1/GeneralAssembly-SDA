-- this will allow us to connect to the database
-- this will format the information being printed in the console to make it easier.. try it without if you want!
\connect ladder  
\x on  

-- 7.1 Who received a 1.5kg package?
-- The result is "Al Gore's Head".
SELECT Client.Name FROM Client
JOIN Package ON Client.AccountNumber = Package.Recipient
WHERE Package.Weight = 1.5;



-- 7.2 What is the total weight of all the packages that he sent?
SELECT SUM(Package.Weight) FROM Package
JOIN Client ON Package.Sender = Client.AccountNumber
WHERE Client.Name = 'Al Gore''s Head';