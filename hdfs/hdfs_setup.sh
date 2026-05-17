#!/bin/bash
hdfs dfs -mkdir -p /retailsphere/raw/amazon
hdfs dfs -mkdir -p /retailsphere/raw/products
hdfs dfs -mkdir -p /retailsphere/raw/clickstream
hdfs dfs -mkdir -p /retailsphere/processed
hdfs dfs -mkdir -p /retailsphere/warehouse
hdfs dfs -put ~/RetailSphere/data/raw/amazon.csv /retailsphere/raw/amazon/
echo "HDFS setup complete!"
