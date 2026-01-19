from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("DataQualityChecks").getOrCreate()

df = spark.read.option("header", "true").csv("hdfs://localhost:9000/data/raw/orders.csv")

print("Null order_id:", df.filter(col("order_id").isNull()).count())
print("Null prod_sku:", df.filter(col("prod_sku").isNull()).count())
print("Negative quantity:", df.filter(col("prod_qty") <= 0).count())

spark.stop()

