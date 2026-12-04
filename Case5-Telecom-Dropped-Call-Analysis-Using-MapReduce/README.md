# Case Study 5: Telecom Dropped Call Analysis Using MapReduce

## Objective
Analyze telecom call detail records and identify dropped calls by tower.

## Technologies
- Java
- Hadoop MapReduce
- HDFS

## Input
cdr_20261001.log

## Implementation
1. Read telecom call detail records.
2. Identify dropped calls using the Mapper.
3. Group dropped calls by tower.
4. Count dropped calls using the Reducer.
5. Use a custom Partitioner for tower-based distribution.

## Output
See output/output/dropped_calls/.

## Result
Successfully analyzed dropped calls using Hadoop MapReduce.
