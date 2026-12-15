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
| **dbt** | `dev_env` | Data build tool, with the PostgreSQL and BigQuery adapters pre-installed | N/A |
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

1. Copy `.devcontainer/.env.example` to `.devcontainer/.env` and replace every
   `change-me` value. `.gitignore` already keeps `.env` out of Git.
2. On Linux, set `AIRFLOW_UID` in `.env` to the output of `id -u`, so Airflow can
   write to the mounted folders. Docker Desktop on Mac and Windows needs no change.
3. For BigQuery, save your service account key as `secrets/gcp-key.json`. The
   `secrets/` folder is gitignored too.

### 2. Launch (first time)

```bash
# One-time: set up Airflow's metadata DB and admin user
docker compose -f .devcontainer/docker-compose.yml up airflow-init

# Start the full stack
docker compose -f .devcontainer/docker-compose.yml up -d

# Install dbt packages (dbt_utils) inside dev_env
docker compose -f .devcontainer/docker-compose.yml exec dev_env dbt deps --project-dir dbt_tweber
```

Airflow's UI is then at http://localhost:8080. Log in with `AIRFLOW_ADMIN_USER`
and `AIRFLOW_ADMIN_PASSWORD` from `.env`.

### 3. Add the BigQuery connection in Airflow

Airflow creates a `postgres_source` connection from environment variables on
its own. You add the BigQuery connection by hand, after the webserver starts:

1. Open Admin → Connections and add a new connection with the ID `bigquery_default`.
2. Set the connection type to Google Cloud.
3. Set the key file path to `/opt/secrets/gcp-key.json`, where Airflow sees `secrets/gcp-key.json`.
4. Set your GCP Project ID.

## Running dbt

* **In development:** open the folder in VS Code and choose "Reopen in Container".
  In the terminal, run `cd dbt_tweber && dbt build`. It loads the example seed,
  builds the models and runs the tests against PostgreSQL. Add `--target bigquery`
  to run against BigQuery.
* **Orchestrated:** the example DAG `dbt_pipeline` in `dags/` runs seed, run and
  test with the `airflow-dbt-python` provider. It starts paused: unpause and
  trigger it in the Airflow UI.
* **Spark check:** run `python code/spark_smoke_test.py` in the `dev_env`
  terminal. The Spark UI is at http://localhost:4040 while it runs.

## Directory structure

```
.
├── .devcontainer/
│   ├── Dockerfile              # PySpark/dbt container build
│   ├── airflow.Dockerfile      # Airflow image plus dbt and airflow-dbt-python
│   ├── docker-compose.yml      # The 5 services in the table, plus the one-time airflow-init
│   ├── devcontainer.json       # VS Code configuration
│   ├── requirements.txt        # Python libraries for dev_env
│   └── .env.example            # Template for .env: credentials and settings (Quick start, step 1)
├── code/                       # Jupyter notebooks / Python scripts
│   └── spark_smoke_test.py     # Checks that Spark runs
├── dags/
│   └── dbt_pipeline.py         # Example DAG: dbt seed, run, test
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
│   └── profiles.yml            # dev (PostgreSQL) and bigquery targets, values from .env
├── secrets/                    # gcp-key.json goes here; gitignored
└── .gitignore
```
