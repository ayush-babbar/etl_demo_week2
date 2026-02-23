from pyspark.sql import DataFrame


def transform(df: DataFrame) -> DataFrame:
    return df.filter("amount > 0")
