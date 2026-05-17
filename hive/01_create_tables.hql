CREATE DATABASE IF NOT EXISTS retailsphere_db;
USE retailsphere_db;

CREATE EXTERNAL TABLE IF NOT EXISTS raw_amazon (
    product_id STRING, product_name STRING, category STRING,
    discounted_price STRING, actual_price STRING,
    discount_percentage STRING, rating STRING, rating_count STRING,
    about_product STRING, user_id STRING, user_name STRING,
    review_id STRING, review_title STRING, review_content STRING,
    img_link STRING, product_link STRING
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES ("separatorChar"=",","quoteChar"="\"")
STORED AS TEXTFILE
LOCATION '/retailsphere/raw/amazon/'
TBLPROPERTIES ("skip.header.line.count"="1");

CREATE TABLE IF NOT EXISTS clean_amazon
STORED AS ORC AS
SELECT
    product_id, product_name,
    SPLIT(category, '\\|')[0] AS main_category,
    CAST(REGEXP_REPLACE(discounted_price,'[₹,]','') AS DOUBLE) AS discounted_price,
    CAST(REGEXP_REPLACE(actual_price,'[₹,]','') AS DOUBLE) AS actual_price,
    CAST(REGEXP_REPLACE(discount_percentage,'%','') AS DOUBLE) AS discount_pct,
    CAST(rating AS DOUBLE) AS rating,
    CAST(REGEXP_REPLACE(rating_count,',','') AS INT) AS rating_count
FROM raw_amazon
WHERE rating != 'rating';
