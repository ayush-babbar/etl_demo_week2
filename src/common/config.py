import os

RAW_BUCKET = os.environ["RAW_BUCKET"]
BQ_DATASET = os.environ["BQ_DATASET"]
PROJECT_ID = os.environ["PROJECT_ID"]
REGION     = os.environ.get("REGION", "us-central1")
