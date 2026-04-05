provider "google" {
  project     = "intothedata"
  region      = "us-central1"
  credentials = file("credentials.json")
}

# Create a Dataset (like a database)
resource "google_bigquery_dataset" "news_dataset" {
  dataset_id = "ai_news_data"
  location   = "US"
}

# Create a Table (where the rows of data live)
resource "google_bigquery_table" "news_table" {
  dataset_id          = google_bigquery_dataset.news_dataset.dataset_id
  table_id            = "live_headlines"
  deletion_protection = false

  # The structure of our data
  schema = <<EOF
[
  {"name": "title", "type": "STRING", "mode": "REQUIRED"},
  {"name": "source", "type": "STRING", "mode": "NULLABLE"},
  {"name": "url", "type": "STRING", "mode": "NULLABLE"},
  {"name": "published_at", "type": "TIMESTAMP", "mode": "REQUIRED"}
]
EOF
}