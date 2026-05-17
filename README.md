# 🏢 RetailSphere — Big Data Analytics Platform

## 📌 Overview
End-to-end Big Data pipeline modeled after real MNC e-commerce architecture.
Processes Amazon product data using Hadoop ecosystem tools.

## 🛠 Tech Stack
| Tool | Purpose |
|------|---------|
| HDFS | Data Lake — raw data storage |
| Apache Hive | Data Warehouse — structured tables |
| Apache Spark | Data cleaning + analytics |
| MapReduce | Batch processing — category count |
| PySpark ML | FPGrowth product recommendations |

## 📊 Dataset
- Source: Amazon Sales Dataset (Kaggle)
- Records: 1,465 products
- Categories: Electronics, Computers, Home&Kitchen, etc.

## 🏗 Architecture
Raw Data (CSV)
↓
HDFS (Data Lake)
↓
Hive (Data Warehouse)
↓
Spark (Analytics + ML)
↓
MapReduce (Batch Processing)
↓
Processed Output (Parquet)## 📂 Project Structure
RetailSphere/
├── data/raw/          → Source CSV files
├── hdfs/              → HDFS setup scripts
├── hive/              → HiveQL table scripts
├── mapreduce/         → Mapper and Reducer
├── spark/             → PySpark analytics scripts
└── run_pipeline.sh    → Full pipeline runner## 🚀 How to Run
```bash
bash run_pipeline.sh
```

## 📈 Key Outputs
- Top categories by product count
- Most discounted products
- Average price by category
- Best rated products (rating_count > 1000)
- Product rankings using Window Functions
- Category recommendations using FPGrowth

## 👩‍💻 Author
Nazee | Aspiring Data Engineer
LinkedIn: https://www.linkedin.com/in/a-nazeeha
