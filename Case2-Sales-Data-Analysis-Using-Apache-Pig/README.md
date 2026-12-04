# Case Study 2: Sales Data Analysis Using Apache Pig

## Objective
Analyze sales records and filter products with sales greater than Rs. 10,000.

## Technologies
- Apache Pig 0.18.0
- Hadoop 3.4.3
- Java 17

## Input
sales.csv

## Pig Operations
1. LOAD sales data.
2. FILTER records where sales > 10000.
3. DUMP filtered records.

## Execution
Run from the Case 2 directory:
pig -x local sales.pig

## Expected Output
(101,Mobile,Electronics,25000)
(103,Laptop,Electronics,55000)
(105,Watch,Accessories,15000)

## Execution Evidence
See output/pig_execution.txt.

## Result
Successfully filtered sales records using Apache Pig.
