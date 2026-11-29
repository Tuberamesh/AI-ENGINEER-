import sqlite3

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

cursor.executescript("""
DROP TABLE IF EXISTS sales;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS products;

CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT,
    price REAL
);

CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT
);

CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    product_id INTEGER,
    customer_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY (product_id) REFERENCES products(id),
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

INSERT INTO products VALUES
(1, 'Laptop', 'Electronics', 75000),
(2, 'Keyboard', 'Accessories', 2000),
(3, 'Mouse', 'Accessories', 800),
(4, 'Monitor', 'Electronics', 15000),
(5, 'Headphones', 'Audio', 3000);

INSERT INTO customers VALUES
(1, 'Rahul', 'Bengaluru'),
(2, 'Priya', 'Mumbai'),
(3, 'Arjun', 'Chennai'),
(4, 'Sneha', 'Hyderabad');

INSERT INTO sales VALUES
(1, 1, 1, 2),
(2, 2, 2, 5),
(3, 3, 1, 3),
(4, 4, 3, 1),
(5, 5, 4, 4),
(6, 1, 2, 1),
(7, 3, 3, 10),
(8, 2, 4, 2),
(9, 4, 1, 2),
(10, 5, 2, 3);
""")

conn.commit()
conn.close()

print("Database created successfully!")