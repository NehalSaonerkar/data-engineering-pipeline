# End-to-End Data Engineering Pipeline (HDFS • Hive • Spark • Airflow)

## Overview
This project demonstrates a complete data engineering pipeline built locally on WSL using Hadoop, Hive, Spark, and Airflow.

The pipeline ingests raw e-commerce order data, performs validations and transformations, and orchestrates processing using Airflow.

---

## Dataset
- 100,000 e-commerce order line records
- Each row represents a SKU within an order
- Source format: Excel → CSV

---

## Architecture
Excel
→ CSV Conversion
→ HDFS (Raw Zone)
→ Hive External Table
→ Spark Transformations
→ Curated Parquet Data
→ Airflow Orchestration


---

## Key Concepts Demonstrated

### Ingestion
- Excel to CSV conversion
- Raw data stored in HDFS

### Schema Management
- Hive external table (schema-on-read)
- Raw data immutability preserved

### Spark Processing
- Order-level aggregation
- Single-line vs Multi-line classification
- Incremental processing
- Partitioned writes
- Data quality checks

### Orchestration
- Airflow DAG with dependency checks
- Spark jobs triggered via BashOperator
- Monitored via Airflow UI

---

## Business Insight
Analysis shows that **~97% of orders are single-line orders**, which aligns with typical e-commerce fulfillment patterns.

---

## Tech Stack
- Hadoop HDFS
- Hive
- Spark
- Airflow 2.9 (Python 3.12)
- Python
- WSL (Ubuntu)

---

## How to Run
1. Start HDFS
2. Upload raw data to HDFS
3. Activate Airflow virtual environment
4. Start Airflow webserver & scheduler
5. Trigger DAG from Airflow UI

