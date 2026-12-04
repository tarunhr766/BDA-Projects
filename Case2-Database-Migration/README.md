# Case 2 - Student Database Migration Using MySQL and MongoDB

## Objective
To perform student database operations using MySQL and MongoDB.

## Technologies Used
- MySQL 8.4
- MongoDB 9.0
- Mongosh 2.14

## Files
- student_migration.sql - MySQL database and table creation, insertion and queries.
- mongodb_queries.js - MongoDB insertion, indexing, filtering, sorting, update and delete operations.
- output/mysql_execution.txt - MySQL execution output.
- output/mongodb_execution.txt - MongoDB execution output.

## Operations Performed
1. Create a MySQL database and student table.
2. Insert six student records.
3. Retrieve all student records.
4. Filter students by department.
5. Sort students by age.
6. Create a MongoDB collection and unique index.
7. Insert and retrieve student documents.
8. Update a student record.
9. Delete a student record.
10. Verify the final document count.

## Execution

### MySQL
sudo mysql < student_migration.sql

### MongoDB
mongosh < mongodb_queries.js

## Result
MySQL and MongoDB database operations were executed successfully.
Six student records were inserted into MongoDB. One record was updated and one was deleted, leaving five records.
