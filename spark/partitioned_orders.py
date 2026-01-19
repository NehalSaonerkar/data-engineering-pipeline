from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("PartitionedOrders").getOrCreate()

df = spark.read.option("header", "true").csv("hdfs://localhost:9000/data/raw/orders.csv")

df.write.mode("overwrite") \
  .partitionBy("order_date") \
  .parquet("hdfs://localhost:9000/data/processed/orders_partitioned")

spark.stop()

