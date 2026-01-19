# E-commerce Order Analytics Platform

## Tech Stack
- Hadoop HDFS
- Hive
- Spark
- Airflow
- Python
- WSL (Ubuntu)

## Dataset
- 100,000 e-commerce order line records
- Each record represents a product SKU in an order

## Architecture
Raw Zone (HDFS)
→ Hive External Table (schema-on-read)
→ Spark Transformation
→ Curated Parquet Table
→ Airflow Orchestration

## Business Logic
Orders are classified into:
- Single-line orders (1 SKU)
- Multi-line orders (>1 SKU)

## Key Result
~97% of orders are single-line, validating fulfillment center behavior.

## Pipeline Steps
1. Convert Excel → CSV
2. Load CSV into HDFS
3. Create Hive external table
4. Aggregate orders using Spark
5. Classify order types
6. Orchestrate pipeline using Airflow

## Spark Output
single-line: 82,925  
multi-line: 2,269  

## How to Run
- Start HDFS
- Run Spark job
- Trigger Airflow DAG

