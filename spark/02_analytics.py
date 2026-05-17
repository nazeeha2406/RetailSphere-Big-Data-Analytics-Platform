from pyspark.sql import SparkSession
from pyspark.sql.functions import count, avg, round as spark_round, desc, col

spark = SparkSession.builder \
    .appName("RetailSphere - Analytics") \
    .getOrCreate()

cleaned_df = spark.read \
    .parquet("hdfs://localhost:9000/retailsphere/processed/cleaned_amazon/")

# Query 1 - Top Categories
print("=== Top Categories by Product Count ===")
cleaned_df.groupBy("main_category") \
    .agg(
        count("product_id").alias("total_products"),
        spark_round(avg("rating"), 2).alias("avg_rating")
    ) \
    .orderBy(desc("total_products")) \
    .show(truncate=False)

# Query 2 - Top Discounted Products
print("=== Top 5 Most Discounted Products ===")
cleaned_df.select("product_name","main_category","actual_price","discounted_price","discount_pct") \
    .filter(col("discount_pct").isNotNull()) \
    .orderBy(desc("discount_pct")) \
    .show(5, truncate=False)

# Query 3 - Average Price by Category
print("=== Average Price by Category ===")
cleaned_df.groupBy("main_category") \
    .agg(
        spark_round(avg("actual_price"), 2).alias("avg_actual_price"),
        spark_round(avg("discounted_price"), 2).alias("avg_discounted_price"),
        spark_round(avg("discount_pct"), 2).alias("avg_discount_pct"),
        spark_round(avg("rating"), 2).alias("avg_rating")
    ) \
    .filter(col("main_category").isNotNull()) \
    .orderBy(desc("avg_actual_price")) \
    .show(truncate=False)

# Query 4 - Best Rated Products
print("=== Top 10 Best Rated Products ===")
cleaned_df.select("product_name","main_category","actual_price","discounted_price","rating","rating_count") \
    .filter(col("rating").isNotNull()) \
    .filter(col("rating_count") > 1000) \
    .orderBy(desc("rating"), desc("rating_count")) \
    .show(10, truncate=False)

spark.stop()
