CREATE DATABASE IF NOT EXISTS banking_db;
USE banking_db;
CREATE TABLE IF NOT EXISTS accounts (
 account_id INT PRIMARY KEY AUTO_INCREMENT,
 account_number VARCHAR(100) UNIQUE NOT NULL,
 description VARCHAR(255),
 status VARCHAR(20) DEFAULT 'Active' NOT NULL
);
CREATE TABLE IF NOT EXISTS transactions (
 transaction_id INT PRIMARY KEY AUTO_INCREMENT,
 transaction_reference VARCHAR(150) NOT NULL,
 amount DECIMAL(12,2) NOT NULL,
 transaction_type VARCHAR(100) NOT NULL,
 account_id INT NOT NULL,
 status VARCHAR(20) DEFAULT 'Active',
 FOREIGN KEY (account_id) REFERENCES accounts(account_id)
);
INSERT INTO accounts (account_number, description, status) VALUES ('ACC001', 'Account record 1', 'Active');
INSERT INTO accounts (account_number, description, status) VALUES ('ACC002', 'Account record 2', 'Active');
INSERT INTO accounts (account_number, description, status) VALUES ('ACC003', 'Account record 3', 'Active');
INSERT INTO accounts (account_number, description, status) VALUES ('ACC004', 'Account record 4', 'Active');
INSERT INTO accounts (account_number, description, status) VALUES ('ACC005', 'Account record 5', 'Active');
INSERT INTO transactions (transaction_reference, amount, transaction_type, account_id, status) VALUES ('TXN001', 5000, 'Credit', 1, 'Active');
INSERT INTO transactions (transaction_reference, amount, transaction_type, account_id, status) VALUES ('TXN002', 1000, 'Debit', 1, 'Active');
INSERT INTO transactions (transaction_reference, amount, transaction_type, account_id, status) VALUES ('TXN003', 6000, 'Credit', 2, 'Active');
INSERT INTO transactions (transaction_reference, amount, transaction_type, account_id, status) VALUES ('TXN004', 2000, 'Debit', 2, 'Active');
INSERT INTO transactions (transaction_reference, amount, transaction_type, account_id, status) VALUES ('TXN005', 7000, 'Credit', 3, 'Active');
INSERT INTO transactions (transaction_reference, amount, transaction_type, account_id, status) VALUES ('TXN006', 3000, 'Debit', 3, 'Active');
INSERT INTO transactions (transaction_reference, amount, transaction_type, account_id, status) VALUES ('TXN007', 8000, 'Credit', 4, 'Active');
INSERT INTO transactions (transaction_reference, amount, transaction_type, account_id, status) VALUES ('TXN008', 4000, 'Debit', 4, 'Active');
INSERT INTO transactions (transaction_reference, amount, transaction_type, account_id, status) VALUES ('TXN009', 9000, 'Credit', 5, 'Active');
INSERT INTO transactions (transaction_reference, amount, transaction_type, account_id, status) VALUES ('TXN010', 5000, 'Debit', 5, 'Active');
