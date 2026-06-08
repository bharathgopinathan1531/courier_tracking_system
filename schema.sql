-- COURIER TRACKING SYSTEM
-- DATABASE SCHEMA

CREATE TABLE customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20),
    address TEXT
);

CREATE TABLE packages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    package_name VARCHAR(100) NOT NULL,
    weight FLOAT NOT NULL,
    package_type VARCHAR(50),
    customer_id INTEGER NOT NULL,
    FOREIGN KEY (customer_id)
        REFERENCES customers(id)
);

CREATE TABLE shipments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    package_id INTEGER NOT NULL,
    shipment_status VARCHAR(50) DEFAULT 'Pending',
    shipment_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    delivery_date DATETIME,
    FOREIGN KEY (package_id)
        REFERENCES packages(id)
);

CREATE TABLE tracking (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tracking_id VARCHAR(100) UNIQUE NOT NULL,
    shipment_id INTEGER NOT NULL,
    current_location VARCHAR(200),
    FOREIGN KEY (shipment_id)
        REFERENCES shipments(id)
);

-- LEVEL 6 SQL TASKS

-- 1. Customers with highest number of shipments
SELECT
    c.id,
    c.name,
    COUNT(s.id) AS shipment_count
FROM customers c
JOIN packages p ON c.id = p.customer_id
JOIN shipments s ON p.id = s.package_id
GROUP BY c.id, c.name
ORDER BY shipment_count DESC;

-- 2. Total delivered packages
SELECT COUNT(*) AS total_delivered_packages
FROM shipments
WHERE shipment_status = 'Delivered';

-- 3. List pending shipments
SELECT *
FROM shipments
WHERE shipment_status = 'Pending';

-- 4. Monthly shipment report
SELECT
    strftime('%Y-%m', shipment_date) AS month,
    COUNT(*) AS total_shipments
FROM shipments
GROUP BY month
ORDER BY month;

-- 5. Average delivery time
SELECT
    AVG(
        julianday(delivery_date) -
        julianday(shipment_date)
    ) AS average_delivery_days
FROM shipments
WHERE delivery_date IS NOT NULL;

-- 6. Rank customers by shipment count
SELECT
    c.id,
    c.name,
    COUNT(s.id) AS shipment_count,
    RANK() OVER (
        ORDER BY COUNT(s.id) DESC
    ) AS customer_rank
FROM customers c
JOIN packages p ON c.id = p.customer_id
JOIN shipments s ON p.id = s.package_id
GROUP BY c.id, c.name;