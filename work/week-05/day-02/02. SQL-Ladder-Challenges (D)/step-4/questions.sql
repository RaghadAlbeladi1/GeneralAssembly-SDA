-- this will allow us to connect to the database
-- this will format the information being printed in the console to make it easier.. try it without if you want!
\connect ladder  
\x on

--4.1 Select all warehouses.
SELECT * FROM Warehouses;

--4.2 Select all boxes with a value larger than $150.
SELECT * FROM Boxes WHERE Value > 150;

--4.3 Select all distinct contents in all the boxes.
SELECT DISTINCT Contents FROM Boxes;

--4.4 Select the average value of all the boxes.
SELECT AVG(Value) FROM Boxes;

--4.5 Select the warehouse code and the average value of the boxes in each warehouse.
SELECT Warehouse, AVG(Value) 
FROM Boxes 
GROUP BY Warehouse;
--4.6 Same as previous exercise, but select only those warehouses where the average value of the boxes is greater than 150.
SELECT Warehouse, AVG(Value) 
FROM Boxes 
GROUP BY Warehouse 
HAVING AVG(Value) > 150;
--4.7 Select the code of each box, along with the name of the city the box is located in.
SELECT Boxes.Code, Warehouses.City
FROM Boxes
JOIN Warehouses ON Boxes.Warehouse = Warehouses.Code;
--4.8 Select the warehouse codes, along with the number of boxes in each warehouse.
SELECT Warehouse, COUNT(*) 
FROM Boxes 
GROUP BY Warehouse;
--4.9 Select the codes of all warehouses that are saturated (a warehouse is saturated if the number of boxes in it is larger than the warehouse's capacity).
SELECT Warehouses.Code
FROM Warehouses
JOIN Boxes ON Warehouses.Code = Boxes.Warehouse
GROUP BY Warehouses.Code, Warehouses.Capacity
HAVING COUNT(Boxes.Code) > Warehouses.Capacity;
--4.10 Select the codes of all the boxes located in Chicago.
SELECT Boxes.Code 
FROM Boxes 
JOIN Warehouses ON Boxes.Warehouse = Warehouses.Code 
WHERE Warehouses.Location = 'Chicago';

--4.11 Create a new warehouse in New York with a capacity for 3 boxes.
INSERT INTO Warehouses VALUES (6, 'New York', 3);
SELECT * FROM Warehouses;

--4.12 Create a new box, with code "H5RT", containing "Papers" with a value of $200, and located in warehouse 2.
INSERT INTO Boxes VALUES ('H5RT', 'Papers', 200, 2);
SELECT * FROM Boxes;
--4.13 Reduce the value of all boxes by 15%.
UPDATE Boxes SET Value = Value * 0.85;
SELECT * FROM Boxes;
--4.14 Remove all boxes with a value lower than $100.
DELETE FROM Boxes WHERE Value < 100;
SELECT * FROM Boxes;
-- 4.15 Remove all boxes from saturated warehouses.
DELETE FROM Boxes 
WHERE Warehouse IN (
    SELECT Warehouses.Code 
    FROM Warehouses 
    JOIN Boxes ON Warehouses.Code = Boxes.Warehouse 
    GROUP BY Warehouses.Code, Warehouses.Capacity 
    HAVING COUNT(Boxes.Code) > Warehouses.Capacity
);
SELECT * FROM Boxes;

-- 4.16 Add Index for column "Warehouse" in table "boxes"
-- !!!NOTE!!!: index should NOT be used on small tables in practice
CREATE INDEX idx_warehouse ON Boxes(Warehouse);
-- 4.17 Print all the existing indexes
-- !!!NOTE!!!: index should NOT be used on small tables in practice
SELECT * FROM pg_indexes WHERE tablename = 'boxes';

-- 4.18 Remove (drop) the index you added just
-- !!!NOTE!!!: index should NOT be used on small tables in practice
DROP INDEX idx_warehouse;


-- this will allow us to connect to the database
-- this will format the information being printed in the console to make it easier.. try it without if you want!
SELECT * FROM Warehouses;
SELECT * FROM Boxes;