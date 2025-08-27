-- Drop tables if they exist (for re-run)
DROP TABLE IF EXISTS sales;
DROP TABLE IF EXISTS vehicles;
DROP TABLE IF EXISTS salespeople;
DROP TABLE IF EXISTS customers;

-- Create Vehicles table
CREATE TABLE vehicles (
    id SERIAL PRIMARY KEY,
    brand VARCHAR(50) NOT NULL,
    model VARCHAR(50) NOT NULL,
    year INT NOT NULL,
    price DECIMAL(10,2) NOT NULL
);

-- Create Salespeople table
CREATE TABLE salespeople (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20)
);

-- Create Customers table
CREATE TABLE customers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20)
);

-- Create Sales table
CREATE TABLE sales (
    id SERIAL PRIMARY KEY,
    vehicle_id INT NOT NULL REFERENCES vehicles(id) ON DELETE CASCADE,
    customer_id INT NOT NULL REFERENCES customers(id) ON DELETE CASCADE,
    salesperson_id INT NOT NULL REFERENCES salespeople(id) ON DELETE CASCADE,
    sale_date DATE NOT NULL,
    sale_price DECIMAL(10,2) NOT NULL
);

-- ---------------------------
-- Insert sample data
-- ---------------------------

-- Vehicles
INSERT INTO vehicles (brand, model, year, price) VALUES
('Toyota', 'Corolla', 2021, 20000.00),
('Honda', 'Civic', 2022, 22000.00),
('Ford', 'Mustang', 2020, 35000.00),
('BMW', 'X5', 2023, 60000.00),
('Audi', 'A4', 2022, 40000.00),
('Mercedes', 'C-Class', 2021, 42000.00),
('Tesla', 'Model 3', 2023, 50000.00),
('Nissan', 'Altima', 2020, 21000.00),
('Chevrolet', 'Camaro', 2021, 33000.00),
('Hyundai', 'Elantra', 2022, 19000.00);

SELECT * FROM vehicles;


-- Salespeople
INSERT INTO salespeople (name, email, phone) VALUES
('Alice Johnson', 'alice@example.com', '1234567890'),
('Bob Smith', 'bob@example.com', '0987654321'),
('Charlie Lee', 'charlie@example.com', '1112223333'),
('David Kim', 'david@example.com', '4445556666'),
('Eva Brown', 'eva@example.com', '7778889999'),
('Frank White', 'frank@example.com', '2223334444'),
('Grace Green', 'grace@example.com', '5556667777'),
('Hannah Black', 'hannah@example.com', '8889990000'),
('Ian Blue', 'ian@example.com', '9990001111'),
('Jane Gray', 'jane@example.com', '3334445555');

SELECT * FROM salespeople;

-- Customers
INSERT INTO customers (name, email, phone) VALUES
('Michael Scott', 'michael@example.com', '1010101010'),
('Pam Beesly', 'pam@example.com', '2020202020'),
('Jim Halpert', 'jim@example.com', '3030303030'),
('Dwight Schrute', 'dwight@example.com', '4040404040'),
('Angela Martin', 'angela@example.com', '5050505050'),
('Kevin Malone', 'kevin@example.com', '6060606060'),
('Oscar Martinez', 'oscar@example.com', '7070707070'),
('Stanley Hudson', 'stanley@example.com', '8080808080'),
('Phyllis Vance', 'phyllis@example.com', '9090909090'),
('Meredith Palmer', 'meredith@example.com', '1111111111');

SELECT * FROM customers;

-- Sales (linking vehicles, customers, and salespeople)
INSERT INTO sales (vehicle_id, customer_id, salesperson_id, sale_date, sale_price) VALUES
(1, 1, 1, '2023-01-15', 20000.00),
(2, 2, 2, '2023-02-20', 22000.00),
(3, 3, 3, '2023-03-10', 35000.00),
(4, 4, 4, '2023-04-05', 60000.00),
(5, 5, 5, '2023-05-18', 40000.00),
(6, 6, 6, '2023-06-22', 42000.00),
(7, 7, 7, '2023-07-30', 50000.00),
(8, 8, 8, '2023-08-14', 21000.00),
(9, 9, 9, '2023-09-07', 33000.00),
(10, 10, 10, '2023-10-01', 19000.00);

SELECT * FROM sales;
