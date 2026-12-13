CREATE DATABASE IF NOT EXISTS hospital_db;
USE hospital_db;
CREATE TABLE IF NOT EXISTS doctors (
 doctor_id INT PRIMARY KEY AUTO_INCREMENT,
 doctor_name VARCHAR(100) NOT NULL,
 description VARCHAR(255),
 status VARCHAR(20) DEFAULT 'Active' NOT NULL
);
CREATE TABLE IF NOT EXISTS appointments (
 appointment_id INT PRIMARY KEY AUTO_INCREMENT,
 patient_name VARCHAR(150) NOT NULL,
 consultation_fee DECIMAL(12,2) NOT NULL,
 appointment_date DATE NOT NULL,
 doctor_id INT NOT NULL,
 status VARCHAR(20) DEFAULT 'Active',
 FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id)
);
INSERT INTO doctors (doctor_name, description, status) VALUES ('Dr. Rao', 'Doctor record 1', 'Active');
INSERT INTO doctors (doctor_name, description, status) VALUES ('Dr. Shah', 'Doctor record 2', 'Active');
INSERT INTO doctors (doctor_name, description, status) VALUES ('Dr. Sen', 'Doctor record 3', 'Active');
INSERT INTO doctors (doctor_name, description, status) VALUES ('Dr. Jain', 'Doctor record 4', 'Active');
INSERT INTO doctors (doctor_name, description, status) VALUES ('Dr. Das', 'Doctor record 5', 'Active');
INSERT INTO appointments (patient_name, consultation_fee, appointment_date, doctor_id, status) VALUES ('Aarav', 500, '2027-01-01', 1, 'Active');
INSERT INTO appointments (patient_name, consultation_fee, appointment_date, doctor_id, status) VALUES ('Diya', 600, '2027-01-02', 1, 'Active');
INSERT INTO appointments (patient_name, consultation_fee, appointment_date, doctor_id, status) VALUES ('Kabir', 700, '2027-01-03', 2, 'Active');
INSERT INTO appointments (patient_name, consultation_fee, appointment_date, doctor_id, status) VALUES ('Meera', 800, '2027-01-04', 2, 'Active');
INSERT INTO appointments (patient_name, consultation_fee, appointment_date, doctor_id, status) VALUES ('Rohan', 900, '2027-01-05', 3, 'Active');
INSERT INTO appointments (patient_name, consultation_fee, appointment_date, doctor_id, status) VALUES ('Isha', 1000, '2027-01-06', 3, 'Active');
INSERT INTO appointments (patient_name, consultation_fee, appointment_date, doctor_id, status) VALUES ('Arjun', 600, '2027-01-07', 4, 'Active');
INSERT INTO appointments (patient_name, consultation_fee, appointment_date, doctor_id, status) VALUES ('Tara', 700, '2027-01-08', 4, 'Active');
INSERT INTO appointments (patient_name, consultation_fee, appointment_date, doctor_id, status) VALUES ('Vikram', 800, '2027-01-09', 5, 'Active');
INSERT INTO appointments (patient_name, consultation_fee, appointment_date, doctor_id, status) VALUES ('Neha', 900, '2027-01-10', 5, 'Active');
