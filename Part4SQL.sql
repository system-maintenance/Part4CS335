DROP DATABASE MuskieCo;

CREATE DATABASE MuskieCo;
USE MuskieCo;

CREATE TABLE Store (
storeID INT UNSIGNED AUTO_INCREMENT PRIMARY KEY, -- assumes unsigned # of stores
storeAddress VARCHAR (100) NOT NULL, -- assumes only 100 chars. in address
phoneNumber VARCHAR(12),
CHECK (phoneNumber LIKE '%-%-%')
);

CREATE TABLE Staff (
	staffID INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR (50) NOT NULL,
    age INT UNSIGNED,
    address VARCHAR (100),
    title VARCHAR (50),
    phoneNumber VARCHAR (12),
    email VARCHAR (40),
    employDate DATE,
    CHECK (email LIKE '%@%.%'),
    CHECK (phoneNumber LIKE '%-%-%')
);

CREATE TABLE Merchandise (
	productID INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    productName VARCHAR (50) NOT NULL,
    buyPrice INT UNSIGNED,
    sellPrice INT UNSIGNED
);

CREATE TABLE Customer (
	customerID INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    firstName VARCHAR (30),
    lastName VARCHAR (30),
    email VARCHAR (40) UNIQUE, -- only one email per member
    phone VARCHAR (12),
    address VARCHAR (100),
	status BIT NOT NULL DEFAULT 0, -- defaults to 0, which is not a member, 
    CHECK (email LIKE '%@%.%'),
    CHECK (phone LIKE '%-%-%')
);

CREATE TABLE SignUp (
	date DATE,
    customerID INT UNSIGNED UNIQUE PRIMARY KEY,
    storeID INT UNSIGNED,
    staffID INT UNSIGNED,
    FOREIGN KEY (customerID) REFERENCES Customer (customerID),
    FOREIGN KEY (storeID) REFERENCES Store (storeID),
    FOREIGN KEY (staffID) REFERENCES Staff (staffID)
);

CREATE TABLE Transaction (
	transactionID INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    purchaseDate DATE,
    totalPrice DECIMAL (12,2) NOT NULL,
    storeID INT UNSIGNED,
    customerID INT UNSIGNED,
    FOREIGN KEY (customerID) REFERENCES Customer (customerID),
    FOREIGN KEY (storeID) REFERENCES Store (storeID)
);

CREATE TABLE TransactQuant (
	quantity INT UNSIGNED NOT NULL,
    productID INT UNSIGNED,
    transactionID INT UNSIGNED,
    FOREIGN KEY (productID) REFERENCEs Merchandise (productID),
    FOREIGN KEY (transactionID) REFERENCES Transaction (transactionID)
);

CREATE TABLE StoreStock (
	quantity INT UNSIGNED,
    productID INT UNSIGNED,
    storeID INT UNSIGNED,
    FOREIGN KEY (productID) REFERENCEs Merchandise (productID),
    FOREIGN KEY (storeID) REFERENCES Store (storeID)
);

CREATE TABLE Discount (
	startDate DATE, -- not product can have discount start at same time
    endDate DATE,
    dollarsOff DECIMAL (8,2),
    percentOff INT UNSIGNED,
    productID INT UNSIGNED,
	PRIMARY KEY (startDate, productID),
	FOREIGN KEY (productID) REFERENCEs Merchandise (productID)
);

CREATE TABLE WorksAt (
	storeID INT UNSIGNED,
    staffID INT UNSIGNED,
    PRIMARY KEY (storeID, staffID),
    FOREIGN KEY (storeID) REFERENCES Store (storeID),
    FOREIGN KEY (staffID) REFERENCES Staff (staffID)
);

USE MuskieCo;

INSERT INTO Store VALUES (1, "100 Store Dr",'100-100-1000');
INSERT INTO Store VALUES (2, "102 Store Dr",'101-100-1000');
INSERT INTO Store VALUES (3, "104 Store Dr",'110-100-1000');
INSERT INTO Store VALUES (4, "106 Store Dr",'111-100-1000');
INSERT INTO Store VALUES (5, "108 Store Dr",'011-100-1000');

SELECT * FROM Store;

INSERT INTO Staff VALUES (1, "John Doe", 40, "Owner Ave", "General Manager", "111-111-1111", "jdoe@outlook.com", '2001-01-1');
INSERT INTO Staff VALUES (2, "Bob Robert", 35, "Address Dr", "Human Resources", '222-222-2222', "robertb@outlook.com", '2002-02-02');
INSERT INTO Staff VALUES (3, "Joe Schmoe", 20, "Somewhere Street", "Inventory", '333-333-3333', "jschmoe@gmail.com", '2003-03-03');
INSERT INTO Staff VALUES (4, "Polly Placeholder", 45, "Random Dr", "Cashier", '444-444-4444', "placeholder@gmail.com", '2004-04-04');
INSERT INTO Staff VALUES (5, "Jane Doe", 30, "Place Ave", "Assistant Manager", '555-555-5555', "doej123@gmail.com", '2005-05-05');

SELECT * FROM Staff;

INSERT INTO Merchandise VALUES (1, "Blanket", 12.50, 15.00);
INSERT INTO Merchandise VALUES (2, "Instant Coffee", 1.99, 4.99);
INSERT INTO Merchandise VALUES (3, "Lamp", 8.59, 12.49);
INSERT INTO Merchandise VALUES (4, "Phone Case", 3.99, 9.99);
INSERT INTO Merchandise VALUES (5, "Boxed Candy", 1.00, 1.25);

SELECT * FROM Merchandise;

INSERT INTO Customer VALUES(1, "John", "Something", "something@outlook.com", "123-456-7891", "Street Ave", 1);
INSERT INTO Customer VALUES(2, "Trina", "Think", "thinkt@outlook.com", "121-212-1212", "Avenue Dr", 1);
INSERT INTO Customer VALUES(3, "Some", "Body", "somebody@gmail.com", "232-232-2323", "Place Street", 1);
INSERT INTO Customer VALUES(4, "Dohn", "Joe", "joe123@outlook.com", "454-454-4545", "Customer Ln", 1);
INSERT INTO Customer VALUES(5, "Bobert", "Robs", "robbobert@outlook.com", "987-654-3210", "Member Street", 1);

SELECT * FROM Customer;

INSERT INTO SignUp VALUES("2026-01-01", 1, 3, 4);
INSERT INTO SignUp VALUES("2026-02-02", 2, 2, 3);
INSERT INTO SignUp VALUES("2026-03-03", 3, 3, 5);
INSERT INTO SignUp VALUES("2026-04-04", 4, 2, 5);
INSERT INTO SignUp VALUES("2026-05-05", 5, 1, 4);

SELECT * FROM SignUp;

INSERT INTO Transaction VALUES(1, "2025-09-15", 15.00, 1, 1);
INSERT INTO Transaction VALUES(2, "2025-08-15", 12.49, 3, 2);
INSERT INTO Transaction VALUES(3, "2025-07-15", 3.00, 3, 1);
INSERT INTO Transaction VALUES(4, "2025-06-15", 22.48, 4, 3);
INSERT INTO Transaction VALUES(5, "2025-05-15", 4.99, 5, 4);

SELECT * FROM Transaction;

INSERT INTO TransactQuant VALUES(1, 1, 1);
INSERT INTO TransactQuant VALUES(1, 3, 2);
INSERT INTO TransactQuant VALUES(3, 5, 3);
INSERT INTO TransactQuant VALUES(3, 5, 3);
INSERT INTO TransactQuant VALUES(3, 5, 3);
INSERT INTO TransactQuant VALUES(2, 3, 4);
INSERT INTO TransactQuant VALUES(2, 4, 4);
INSERT INTO TransactQuant VALUES(1, 2, 5);

SELECT * FROM TransactQuant;

INSERT INTO StoreStock VALUES(25, 1, 1);
INSERT INTO StoreStock VALUES(50, 2, 3);
INSERT INTO StoreStock VALUES(75, 3, 3);
INSERT INTO StoreStock VALUES(30, 4, 2);
INSERT INTO StoreStock VALUES(25, 2, 5);

SELECT * FROM StoreStock;

INSERT INTO Discount VALUES("2025-07-14", "2025-07-16", 0.25, 20, 5);
INSERT INTO Discount VALUES("2024-07-14", "2025-07-16", 0.25, 20, 4);
INSERT INTO Discount VALUES("2023-07-14", "2025-07-16", 0.25, 20, 3);
INSERT INTO Discount VALUES("2022-07-14", "2025-07-16", 0.25, 20, 2);
INSERT INTO Discount VALUES("2021-07-14", "2025-07-16", 0.25, 20, 1);

SELECT * FROM Discount;

INSERT INTO WorksAt VALUES(1,1);
INSERT INTO WorksAt VALUES(3,2);
INSERT INTO WorksAt VALUES(3,3);
INSERT INTO WorksAt VALUES(4,4);
INSERT INTO WorksAt VALUES(4,5);

SELECT * FROM WorksAT;