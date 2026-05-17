#!/bin/bash

echo "================================================"
echo "   RetailSphere Big Data Pipeline Starting..."
echo "================================================"

echo ""
echo "STEP 1 → Starting Hadoop..."
start-all.sh
sleep 5

echo ""
echo "STEP 2 → Uploading Data to HDFS..."
hdfs dfs -mkdir -p /retailsphere/raw/amazon
hdfs dfs -put -f ~/RetailSphere/data/raw/amazon.csv /retailsphere/raw/amazon/
echo "Data uploaded to HDFS ✅"

echo ""
echo "STEP 3 → Creating Hive Tables..."
hive -f ~/RetailSphere/hive/01_create_tables.hql
echo "Hive tables created ✅"

echo ""
echo "STEP 4 → Running Spark Data Cleaning..."
spark-submit ~/RetailSphere/spark/01_data_cleaning.py
echo "Data cleaning done ✅"

echo ""
echo "STEP 5 → Running Spark Analytics..."
spark-submit ~/RetailSphere/spark/02_analytics.py
echo "Analytics done ✅"

echo ""
echo "STEP 6 → Running Spark Window Functions..."
spark-submit ~/RetailSphere/spark/03_window_functions.py
echo "Window functions done ✅"

echo ""
echo "STEP 7 → Running FPGrowth Recommendations..."
spark-submit ~/RetailSphere/spark/04_fpgrowth.py
echo "FPGrowth done ✅"

echo ""
echo "STEP 8 → Running MapReduce Job..."
hdfs dfs -rm -r -f /retailsphere/processed/category_count
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -files /home/nazee/RetailSphere/mapreduce/mapper.py,/home/nazee/RetailSphere/mapreduce/reducer.py \
  -input  /retailsphere/raw/amazon/ \
  -output /retailsphere/processed/category_count \
  -mapper  "python3 mapper.py" \
  -reducer "python3 reducer.py"
echo "MapReduce done ✅"

echo ""
echo "================================================"
echo "   Pipeline Complete! 🎉"
echo "================================================"
