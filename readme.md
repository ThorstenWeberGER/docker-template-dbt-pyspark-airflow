![Dockerized data stack: Spark, dbt, PostgreSQL and Airflow on your laptop, in one Compose file. The diagram shows the five services, dev_env on port 4040, postgres_db on 5433, airflow-webserver on 8080, airflow_db on 5434 and airflow-scheduler with no port, above the Quick Start commands](docs/hero-banner.png)

# Dockerized data analytics and engineering stack

A complete, fully containerized environment for building and orchestrating data
pipelines with **PySpark, dbt, PostgreSQL and Apache Airflow**. It is
reproducible, cloud-independent, and ready for real pipelines.

The stack is a stable, secure playground for typical data analytics and data
engineering tasks. Docker Compose configures all of it, and the setup is
optimized for development with VS Code Dev Containers.

## Why this project

Reproducibility matters as much as the pipeline logic itself. With one command,
you can spin up an entire data stack on a laptop: warehouse, transformation
layer and orchestration. The first launch takes a few more steps, listed under
[Quick start](#quick-start). It is independent of any cloud provider, and you
can hand it to a teammate with identical results.

Secrets stay out of code entirely, in a gitignored `.env` file. Both dbt and
Python scripts can use the same variables.

## Skills demonstrated

* Containerizing a multi-service data stack with Docker Compose (5 services: dev environment, Postgres, Airflow webserver/scheduler/DB)
* Configuring dbt against both PostgreSQL and BigQuery targets
* Setting up Airflow connections and DAG-based orchestration for dbt runs
* Managing secrets in a gitignored `.env` file, separate from application code
* Using Dev Container tooling for a reproducible, IDE-integrated developer experience

## Components and services

| Component | Service name | Purpose | External port |
| :--- | :--- | :--- | :--- |
| **Spark** | `dev_env` | Spark and Python in one container; primary VS Code target | 4040 |
| **dbt** | `dev_env` | Data build tool, with the PostgreSQL connector pre-installed | N/A |
| **Postgres DB** | `postgres_db` | PostgreSQL database for source/staging data | 5433 |
| **Airflow Webserver** | `airflow-webserver` | Airflow UI for managing DAGs | 8080 |
| **Airflow Scheduler** | `airflow-scheduler` | Manages DAG scheduling and task execution | N/A |
| **Airflow DB** | `airflow_db` | PostgreSQL database for Airflow metadata | 5434 |

## Requirements

* Docker Desktop, installed and running
* VS Code with the Dev Containers extension
* A GCP service account key (JSON) for BigQuery access, used by both `dev_env` and Airflow

## Quick start

### 1. Configure

Before launching, update two files with your own credentials and paths:

* **`.devcontainer/.env`**: set `POSTGRES_CREDENTIALS` and the dbt settings
* **`.gitignore`**: uncomment the relevant lines so `.env` is never committed

### 2. Launch (first time)

```bash
# One-time: set up Airflow's metadata DB and admin user
docker compose -f .devcontainer/docker-compose.yml up airflow-init

# Start the full stack
docker compose -f .devcontainer/docker-compose.yml up -d

# Install dbt packages (from the dbt project folder)
dbt deps
```

### 3. Add the BigQuery connection in Airflow

Airflow creates a `postgres_source` connection from environment variables on
its own. You add the BigQuery connection by hand, after the webserver starts:

1. Open Admin → Connections and add a new connection with the ID `bigquery_default`.
2. Set the connection type to Google Cloud.
3. Point the service account key file path to its location inside the Airflow container.
4. Set your GCP Project ID.

## Running dbt

* **In development:** connect VS Code to the `dev_env` container and run `dbt debug` / `dbt run --target bigquery` in the integrated terminal
* **Orchestrated:** use the `airflow-dbt-python` provider in DAGs under `./dags`

## Directory structure

```
.
├── .devcontainer/
│   ├── Dockerfile              # PySpark/dbt container build
│   ├── docker-compose.yml      # The 5 services in the table, plus the one-time airflow-init
│   ├── devcontainer.json       # VS Code configuration
│   ├── requirements.txt        # Python libraries for dev_env
│   └── .env                    # Template for env vars, paths and credentials (Quick start, step 1)
├── code/                       # Jupyter notebooks / Python scripts
├── data/
│   └── postgres_data           # Persisted Docker Postgres data
├── dbt_tweber/
│   ├── analysis                # One-off analysis SQL
│   ├── macros                  # Reusable macros
│   ├── models                  # Transformation models
│   ├── seeds                   # Small manually-ingested datasets
│   ├── snapshots               # Snapshot definitions
│   ├── tests                   # Custom model tests
│   ├── dbt_project.yml
│   ├── packages.yml
│   └── profiles.yml
└── .gitignore
```
