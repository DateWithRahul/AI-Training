CREATE DATABASE IF NOT EXISTS ecommerce_db;
USE ecommerce_db;
CREATE TABLE IF NOT EXISTS categories (
 category_id INT PRIMARY KEY AUTO_INCREMENT,
 category_name VARCHAR(100) UNIQUE NOT NULL,
 description VARCHAR(255),
 status VARCHAR(20) DEFAULT 'Active' NOT NULL
);
CREATE TABLE IF NOT EXISTS products (
 product_id INT PRIMARY KEY AUTO_INCREMENT,
 product_name VARCHAR(150) NOT NULL,
 price DECIMAL(10,2) NOT NULL,
 quantity INT NOT NULL,
 brand VARCHAR(100) NOT NULL,
 category_id INT NOT NULL,
 status VARCHAR(20) DEFAULT 'Active',
 FOREIGN KEY (category_id) REFERENCES categories(category_id)
);
INSERT INTO categories (category_name, description, status) VALUES ('Electronics', 'Electronic products and accessories', 'Active');
INSERT INTO categories (category_name, description, status) VALUES ('Furniture', 'Furniture products', 'Active');
INSERT INTO categories (category_name, description, status) VALUES ('Clothing', 'Clothing products', 'Active');
INSERT INTO categories (category_name, description, status) VALUES ('Stationery', 'Stationery products', 'Active');
INSERT INTO categories (category_name, description, status) VALUES ('Home Appliances', 'Home appliances', 'Active');
INSERT INTO products (product_name, price, quantity, brand, category_id, status) VALUES ('Laptop', 65000, 20, 'Dell', 1, 'Active');
INSERT INTO products (product_name, price, quantity, brand, category_id, status) VALUES ('Smartphone', 35000, 30, 'Samsung', 1, 'Active');
INSERT INTO products (product_name, price, quantity, brand, category_id, status) VALUES ('Office Chair', 8500, 15, 'Godrej', 2, 'Active');
INSERT INTO products (product_name, price, quantity, brand, category_id, status) VALUES ('Study Table', 6000, 12, 'Nilkamal', 2, 'Active');
INSERT INTO products (product_name, price, quantity, brand, category_id, status) VALUES ('Shirt', 1800, 50, 'Raymond', 3, 'Active');
INSERT INTO products (product_name, price, quantity, brand, category_id, status) VALUES ('Jeans', 2500, 40, 'Levi’s', 3, 'Active');
INSERT INTO products (product_name, price, quantity, brand, category_id, status) VALUES ('Notebook', 120, 100, 'Classmate', 4, 'Active');
INSERT INTO products (product_name, price, quantity, brand, category_id, status) VALUES ('Pen', 350, 80, 'Parker', 4, 'Active');
INSERT INTO products (product_name, price, quantity, brand, category_id, status) VALUES ('Microwave', 12000, 10, 'LG', 5, 'Active');
INSERT INTO products (product_name, price, quantity, brand, category_id, status) VALUES ('Refrigerator', 32000, 8, 'Samsung', 5, 'Active');
