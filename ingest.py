import os
import requests
from google.cloud import bigquery
from datetime import datetime

# 1. Configuration
API_KEY = "ba63dedff7d14df495abdf7c9f7ad8b9"
PROJECT_ID = "intothedata"
DATASET_TABLE = f"{PROJECT_ID}.ai_news_data.live_headlines"

# 2. Tell Python where your GCP credentials are
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "/app/credentials.json"
client = bigquery.Client()

def fetch_and_load():
    print("Fetching data from NewsAPI...")
    url = f"https://newsapi.org/v2/everything?q=Artificial+Intelligence&sortBy=publishedAt&apiKey={API_KEY}"
    
    response = requests.get(url)
    articles = response.json().get('articles', [])[:10]
    
    rows_to_insert = []
    for art in articles:
        rows_to_insert.append({
            "title": art.get('title', 'No Title'),
            "source": art.get('source', {}).get('name', 'Unknown'),
            "url": art.get('url', ''),
            "published_at": art.get('publishedAt')
        })
    
    print(f"Batch loading {len(rows_to_insert)} rows to BigQuery...")
    
    # NEW CODE: Define a Load Job instead of a Streaming Insert
    job_config = bigquery.LoadJobConfig(
        # This tells BigQuery to append to the table, not overwrite it
        write_disposition=bigquery.WriteDisposition.WRITE_APPEND,
    )

    # Execute the load job
    job = client.load_table_from_json(
        rows_to_insert, 
        DATASET_TABLE, 
        job_config=job_config
    )
    
    # Wait for the job to complete
    job.result() 

    if job.errors:
        print(f"Errors occurred: {job.errors}")
    else:
        print(f"Success! {job.output_rows} rows appended to BigQuery.")

if __name__ == "__main__":
    fetch_and_load()