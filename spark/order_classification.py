from pyspark.sql import SparkSession
from pyspark.sql.functions import countDistinct, sum, when, col

spark = SparkSession.builder \
    .appName("OrderClassification") \
    .getOrCreate()

# Explicitly read from HDFS
orders_df = spark.read \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .csv("hdfs://localhost:9000/data/raw/orders.csv")

orders_df = orders_df.select(
    "order_id",
    "prod_sku",
    "prod_qty"
)

curated_df = orders_df.groupBy("order_id") \
    .agg(
        countDistinct("prod_sku").alias("sku_count"),
        sum("prod_qty").alias("total_quantity")
    ) \
    .withColumn(
        "order_type",
        when(col("sku_count") == 1, "single-line").otherwise("multi-line")
    )

curated_df.groupBy("order_type").count().show()

spark.stop()

