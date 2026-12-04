CREATE DATABASE IF NOT EXISTS student_migration;
USE student_migration;

CREATE TABLE IF NOT EXISTS students (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    department VARCHAR(20),
    semester INT,
    age INT
);

INSERT INTO students VALUES
(1, 'Tarun', 'CSE', 7, 21),
(2, 'Rahul', 'ISE', 7, 21),
(3, 'Pramod', 'CSE', 7, 22),
(4, 'Kiran', 'ECE', 6, 20),
(5, 'Arun', 'CSE', 5, 20),
(6, 'Suresh', 'ME', 7, 22)
ON DUPLICATE KEY UPDATE name=VALUES(name);

SELECT * FROM students;
SELECT * FROM students WHERE department='CSE';
SELECT * FROM students ORDER BY age DESC;
