A = LOAD 'sales.csv'
USING PigStorage(',')
AS (sale_id:int, product:chararray, category:chararray, sales:int);

B = FILTER A BY sales > 10000;

DUMP B;
