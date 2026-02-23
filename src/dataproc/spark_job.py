from pyspark.sql import SparkSession
from extract.gcs_extract import extract
from transform.spark_transform import transform
from load.bq_load import load

spark = SparkSession.builder.appName("etl-botp").getOrCreate()

# Read config from Spark properties (passed by Dataproc submit)
RAW_BUCKET = spark.conf.get("RAW_BUCKET")
BQ_DATASET = spark.conf.get("BQ_DATASET")

df_raw = extract(spark, RAW_BUCKET)
df_transformed = transform(df_raw)
load(df_transformed, BQ_DATASET)
