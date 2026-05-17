from pyspark.sql import SparkSession
from pyspark.sql.functions import col, rank, dense_rank, avg, round as spark_round
from pyspark.sql.window import Window

spark = SparkSession.builder \
    .appName("RetailSphere - Window Functions") \
    .getOrCreate()

cleaned_df = spark.read \
    .parquet("hdfs://localhost:9000/retailsphere/processed/cleaned_amazon/")

window = Window.partitionBy("main_category").orderBy(col("rating").desc())

ranked_df = cleaned_df \
    .filter(col("rating").isNotNull()) \
    .filter(col("main_category").isNotNull()) \
    .withColumn("rank", rank().over(window)) \
    .withColumn("dense_rank", dense_rank().over(window)) \
    .withColumn("avg_category_rating",
        spark_round(avg("rating").over(Window.partitionBy("main_category")), 2))

ranked_df.select(
    "main_category", "product_name",
    "rating", "rank", "dense_rank",
    "avg_category_rating") \
    .filter(col("rank") <= 3) \
    .orderBy("main_category", "rank") \
    .show(20, truncate=False)

spark.stop()
