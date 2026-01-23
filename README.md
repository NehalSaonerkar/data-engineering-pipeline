# E-commerce Order Analytics Platform

## Overview
This project implements an end-to-end data engineering and analytics pipeline to analyze e-commerce order patterns.  
The pipeline processes raw order line data and classifies orders based on SKU count to derive fulfillment insights.

## Tech Stack
- Hadoop HDFS
- Apache Hive
- Apache Spark
- Apache Airflow
- Python
- WSL (Ubuntu)

## Dataset
- ~100,000 e-commerce order line records
- Each record represents a product SKU within an order
- Dataset simulates real-world transactional order data

## Architecture
Raw Zone (HDFS)  
→ Hive External Table (Schema-on-Read)  
→ Spark Transformations  
→ Curated Parquet Dataset  
→ Airflow Orchestration  

## Business Logic
Orders are classified based on the number of SKUs per order:
- **Single-line orders**: Orders containing exactly one SKU
- **Multi-line orders**: Orders containing more than one SKU

This classification helps analyze order fulfillment and warehouse behavior.

## Pipeline Workflow
1. Convert source data from Excel to CSV format
2. Ingest raw CSV data into HDFS (Raw Zone)
3. Create Hive external tables on raw data
4. Perform aggregations and transformations using Spark
5. Classify orders into single-line and multi-line categories
6. Store curated analytics output in Parquet format
7. Orchestrate the pipeline using Apache Airflow

## Analytics Output
- Single-line orders: **82,925**
- Multi-line orders: **2,269**
- ~97% of orders are single-line, validating expected fulfillment patterns

## Key Engineering Concepts Demonstrated
- End-to-end ETL pipeline design
- Schema-on-read using Hive external tables
- Distributed data processing with Spark
- Analytics-focused aggregations
- Workflow orchestration using Airflow
- Curated analytics dataset creation

## How to Run
1. Start Hadoop (HDFS)
2. Execute Spark transformation job
3. Trigger Airflow DAG for orchestration
