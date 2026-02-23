provider "google" {
  project = var.project_id
  region  = var.region
}

# Service Account
resource "google_service_account" "etl_sa" {
  account_id   = "etl-cloudrun-sa"
  display_name = "ETL Cloud Run SA"
}

# IAM
resource "google_project_iam_member" "roles" {
  for_each = toset([
    "roles/storage.objectAdmin",
    "roles/bigquery.admin",
    "roles/dataproc.editor",
    "roles/logging.logWriter"
  ])

  role   = each.value
  member = "serviceAccount:${google_service_account.etl_sa.email}"
  project = var.project_id
}

# GCS
resource "google_storage_bucket" "raw" {
  name          = "${var.project_id}-etl-raw"
  location      = var.region
  force_destroy = true
  uniform_bucket_level_access = true
}

# BigQuery
resource "google_bigquery_dataset" "etl_ds" {
  dataset_id = "etl_demo"
  location   = var.region
}

# Outputs (SOURCE OF TRUTH)
output "raw_bucket" {
  value = google_storage_bucket.raw.name
}

output "bq_dataset" {
  value = google_bigquery_dataset.etl_ds.dataset_id
}

output "service_account" {
  value = google_service_account.etl_sa.email
}
