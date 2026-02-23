from pyspark.sql import SparkSession
from common.config import RAW_BUCKET

def extract(spark: SparkSession):
    return spark.read.csv(
        f"gs://{RAW_BUCKET}/input/input.csv",
        header=True
    )
