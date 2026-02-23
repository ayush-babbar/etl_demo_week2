from google.cloud import dataproc_v1
from common.config import PROJECT_ID, REGION, RAW_BUCKET, BQ_DATASET

def submit_spark_job():
    client = dataproc_v1.BatchControllerClient(
        client_options={
            "api_endpoint": f"{REGION}-dataproc.googleapis.com:443"
        }
    )

    batch = {
        "pyspark_batch": {
            "main_python_file_uri":
                f"gs://{RAW_BUCKET}/spark/spark_job.py"
        },
        "runtime_config": {
            "properties": {
                "RAW_BUCKET": RAW_BUCKET,
                "BQ_DATASET": BQ_DATASET
            }
        }
    }

    client.create_batch(
        parent=f"projects/{PROJECT_ID}/locations/{REGION}",
        batch=batch,
        batch_id="etl-botp-batch"
    )
