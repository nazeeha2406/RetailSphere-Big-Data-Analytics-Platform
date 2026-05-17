from pyspark.sql import SparkSession
from pyspark.sql.functions import split, col, collect_list, array_distinct
from pyspark.ml.fpm import FPGrowth

spark = SparkSession.builder \
    .appName("RetailSphere - FPGrowth") \
    .getOrCreate()

cleaned_df = spark.read \
    .parquet("hdfs://localhost:9000/retailsphere/processed/cleaned_amazon/")

transactions_df = cleaned_df \
    .withColumn("single_user", split(col("user_id"), ",").getItem(0)) \
    .filter(col("main_category").isNotNull()) \
    .groupBy("single_user") \
    .agg(collect_list("main_category").alias("categories")) \
    .withColumn("categories", array_distinct(col("categories")))

fpGrowth = FPGrowth(
    itemsCol="categories",
    minSupport=0.001,
    minConfidence=0.01
)

model = fpGrowth.fit(transactions_df)

print("=== Frequent Itemsets ===")
model.freqItemsets.show(20, truncate=False)

print("=== Association Rules ===")
model.associationRules.show(20, truncate=False)

spark.stop()
