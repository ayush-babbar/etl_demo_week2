from pyspark.sql import DataFrame
from common.config import BQ_DATASET

def load(df: DataFrame):
    df.write.format("bigquery") \
      .option("table", f"{BQ_DATASET}.transactions") \
      .mode("overwrite") \
      .save()
