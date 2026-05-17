from pyspark.sql import SparkSession
from pyspark.sql.functions import regexp_replace, col, split

spark = SparkSession.builder \
    .appName("RetailSphere - Data Cleaning") \
    .getOrCreate()

df = spark.read \
    .option("header", True) \
    .option("inferSchema", True) \
    .option("quote", "\"") \
    .option("escape", "\"") \
    .csv("hdfs://localhost:9000/retailsphere/raw/amazon/amazon.csv")

cleaned_df = df \
    .withColumn("discounted_price",
        regexp_replace(col("discounted_price"), "[₹,]", "").cast("double")) \
    .withColumn("actual_price",
        regexp_replace(col("actual_price"), "[₹,]", "").cast("double")) \
    .withColumn("discount_pct",
        regexp_replace(col("discount_percentage"), "%", "").cast("double")) \
    .withColumn("rating",
        col("rating").cast("double")) \
    .withColumn("rating_count",
        regexp_replace(col("rating_count"), ",", "").cast("integer")) \
    .withColumn("main_category",
        split(col("category"), "\\|").getItem(0))

cleaned_df.write \
    .mode("overwrite") \
    .parquet("hdfs://localhost:9000/retailsphere/processed/cleaned_amazon/")

print("Total Records Cleaned:", cleaned_df.count())
spark.stop()
