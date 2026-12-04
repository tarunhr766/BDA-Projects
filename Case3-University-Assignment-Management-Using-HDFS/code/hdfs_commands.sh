#!/bin/bash

# University Assignment Storage Using HDFS

# Create HDFS directories
hdfs dfs -mkdir -p /university/assignments/{CSE,ECE,ISE,Mechanical,Civil}
hdfs dfs -mkdir -p /university/archive

# Upload assignment files
hdfs dfs -put -f input/cse/* /university/assignments/CSE/
hdfs dfs -put -f input/ece/* /university/assignments/ECE/
hdfs dfs -put -f input/ise/* /university/assignments/ISE/
hdfs dfs -put -f input/mech/* /university/assignments/Mechanical/
hdfs dfs -put -f input/civil/* /university/assignments/Civil/

# List files
hdfs dfs -ls -R /university

# Display file contents
hdfs dfs -cat /university/assignments/CSE/os_assignment2.txt

# Check storage
hdfs dfs -du -h /university/assignments

# Move and rename files
hdfs dfs -mv /university/assignments/CSE/os_assignment2.txt /university/archive/
hdfs dfs -mv /university/assignments/ECE/vlsi_assignment1.txt /university/assignments/ECE/vlsi_lab_assignment1.txt

# Download file
hdfs dfs -get /university/archive/os_assignment2.txt .

# Delete files
hdfs dfs -rm /university/assignments/Civil/civil_assignment.txt
hdfs dfs -rm -r /university/assignments/Mechanical
