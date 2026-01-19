from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("IncrementalOrders").getOrCreate()

df = spark.read.option("header", "true").csv("hdfs://localhost:9000/data/raw/orders.csv")

incremental_df = df.filter(col("order_date") >= "2025-01-15")

incremental_df.write.mode("overwrite").parquet(
    "hdfs://localhost:9000/data/processed/orders_incremental"
)

spark.stop()

