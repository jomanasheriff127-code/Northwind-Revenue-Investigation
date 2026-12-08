CREATE DATABASE IF NOT EXISTS northwind_analytics
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE northwind_analytics;

-- 1. Categories
CREATE TABLE IF NOT EXISTS categories (
    categoryID INT PRIMARY KEY,
    categoryName VARCHAR(100) NOT NULL,
    description TEXT
);

-- 2. Customers
CREATE TABLE IF NOT EXISTS customers (
    customerID VARCHAR(10) PRIMARY KEY,
    companyName VARCHAR(255) NOT NULL,
    contactName VARCHAR(150),
    contactTitle VARCHAR(150),
    city VARCHAR(100),
    country VARCHAR(100)
);

-- 3. Employees
CREATE TABLE IF NOT EXISTS employees (
    employeeID INT PRIMARY KEY,
    employeeName VARCHAR(150) NOT NULL,
    title VARCHAR(150),
    city VARCHAR(100),
    country VARCHAR(100),
    reportsTo INT NULL
);

-- 4. Shippers
CREATE TABLE IF NOT EXISTS shippers (
    shipperID INT PRIMARY KEY,
    companyName VARCHAR(255) NOT NULL
);

-- 5. Products
CREATE TABLE IF NOT EXISTS products (
    productID INT PRIMARY KEY,
    productName VARCHAR(255) NOT NULL,
    quantityPerUnit VARCHAR(150),
    unitPrice DECIMAL(12,2) NOT NULL,
    discontinued TINYINT NOT NULL,
    categoryID INT NOT NULL,

    FOREIGN KEY (categoryID)
        REFERENCES categories(categoryID)
);

-- 6. Orders
CREATE TABLE IF NOT EXISTS orders (
    orderID INT PRIMARY KEY,
    customerID VARCHAR(10) NOT NULL,
    employeeID INT NOT NULL,
    orderDate DATE NOT NULL,
    requiredDate DATE NOT NULL,
    shippedDate DATE NULL,
    shipperID INT NOT NULL,
    freight DECIMAL(12,2),
    shippingStatus VARCHAR(50),

    FOREIGN KEY (customerID)
        REFERENCES customers(customerID),

    FOREIGN KEY (employeeID)
        REFERENCES employees(employeeID),

    FOREIGN KEY (shipperID)
        REFERENCES shippers(shipperID)
);

-- 7. Order Details
CREATE TABLE IF NOT EXISTS order_details (
    orderID INT NOT NULL,
    productID INT NOT NULL,
    unitPrice DECIMAL(12,2) NOT NULL,
    quantity INT NOT NULL,
    discount DECIMAL(6,4) NOT NULL,

    PRIMARY KEY (orderID, productID),

    FOREIGN KEY (orderID)
        REFERENCES orders(orderID),

    FOREIGN KEY (productID)
        REFERENCES products(productID)
);

SHOW TABLES;