# Project Aqueduct: Classical History ELT Pipeline

An end-to-end ELT data pipeline that ingests, stages, transforms, and validates historical datasets from the ancient Mediterranean world. Built following the architectural patterns in _Data Pipelines Pocket Reference_ by James Densmore.

## Tech Stack

- **Ingestion:** Custom Python (`requests`, `boto3`, `psycopg2`)
- **Data Lake (Raw Storage):** AWS S3
- **Data Warehouse:** PostgreSQL
- **Transformation & Testing:** dbt (`dbt-core`)
- **Orchestration:** Apache Airflow
- **Environment:** WSL2 (Ubuntu)

## Data Sources

1. **Pleiades Gazetteer:** Ancient Mediterranean places, names, and geographic coordinates (bulk file ingestion).
2. **Epigraphic Database Heidelberg (EDH):** Roman inscriptions linked to Pleiades location IDs (REST API ingestion).

## Project Structure

```text
classical-history-elt/
├── extract/      # Python scripts for API & bulk file ingestion to S3
├── load/         # S3-to-PostgreSQL staging loaders
├── transform/    # dbt models (staging views & dimensional marts) and tests
├── dags/         # Apache Airflow DAG definitions
├── .gitignore
└── README.md
```

## Setup

1. **Create and activate a virtual environment, then install dependencies:**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Configure AWS credentials:**

   Create a `pipeline.conf` file inside the `extract/` directory (this file is gitignored) with your AWS credentials and target S3 bucket:

   ```ini
   [aws_boto_credentials]
   access_key = YOUR_AWS_ACCESS_KEY
   secret_key = YOUR_AWS_SECRET_KEY
   bucket_name = YOUR_S3_BUCKET_NAME
   account_id = YOUR_AWS_ACCOUNT_ID
   ```

## Usage

Run the EDH extraction script from the project root to pull inscriptions from the Epigraphic Database Heidelberg REST API, flatten the JSON into a pipe-delimited CSV, and upload it to `s3://<bucket_name>/raw/edh/`:

```bash
source venv/bin/activate
python3 extract/extract_edh.py
```