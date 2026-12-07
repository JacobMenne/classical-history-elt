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
