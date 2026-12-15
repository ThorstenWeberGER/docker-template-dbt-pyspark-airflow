![Dockerized data stack: Spark, dbt, PostgreSQL and Airflow on your laptop, in one Compose file. The diagram shows the five services, dev_env on port 4040, postgres_db on 5433, airflow-webserver on 8080, airflow_db on 5434 and airflow-scheduler with no port, above the Quick Start commands](docs/hero-banner.png)

# Dockerized Data Analytics & Engineering Stack 🚀

> **For Recruiters:** A fully containerized data engineering stack (Spark, dbt, PostgreSQL, Airflow) — reproducible, cloud-independent, and ready to orchestrate real pipelines.

This repository provides a complete, containerized environment for building and orchestrating data pipelines using **PySpark, dbt, PostgreSQL, and Apache Airflow**. It's a stable, secure playground for typical data analytics and data engineering tasks, configured entirely via Docker Compose and optimized for development with VS Code Dev Containers.

**Key components:** Spark · Python · dbt · PostgreSQL · Airflow
**Requirements:** Docker Desktop, VS Code (with the Dev Containers extension)

## Why This Project

Reproducibility matters as much as the pipeline logic itself. This setup lets you spin up an entire data stack — warehouse, transformation layer, and orchestration — on a laptop with one command, independent of any cloud provider, and hand it to a teammate with identical results. Secrets are kept out of code entirely via a gitignored `.env` file, with the same variables available to both dbt and Python scripts.

## Skills Demonstrated

* Containerizing a multi-service data stack with Docker Compose (5 services: dev environment, Postgres, Airflow webserver/scheduler/DB)
* Configuring dbt against both PostgreSQL and BigQuery targets
* Setting up Airflow connections and DAG-based orchestration for dbt runs
* Secure secrets management (`.env`, gitignored) separate from application code
* Dev Container tooling for a reproducible, IDE-integrated developer experience

## Key Components and Services

| Component | Service Name | Purpose | External Port |
| :--- | :--- | :--- | :--- |
| **Spark** | `dev_env` | Spark and Python in one container; primary VS Code target | 4040 |
| **dbt** | `dev_env` | Data build tool, with the PostgreSQL connector pre-installed | N/A |
| **Postgres DB** | `postgres_db` | PostgreSQL database for source/staging data | 5433 |
| **Airflow Webserver** | `airflow-webserver` | Airflow UI for managing DAGs | 8080 |
| **Airflow Scheduler** | `airflow-scheduler` | Manages DAG scheduling and task execution | N/A |
| **Airflow DB** | `airflow_db` | PostgreSQL database for Airflow metadata | 5434 |

## Quick Start

### 1. Prerequisites

* Docker Desktop, installed and running
* VS Code with the Dev Containers extension
* A GCP service account key (JSON) for BigQuery access, used by both `dev_env` and Airflow

### 2. Configuration

Before launching, update two files with your own credentials and paths:

* **`.devcontainer/.env`** — set `POSTGRES_CREDENTIALS` and the dbt settings
* **`.gitignore`** — uncomment the relevant lines so `.env` is never committed

### 3. Launch (first time)

```bash
# One-time: set up Airflow's metadata DB and admin user
docker compose -f .devcontainer/docker-compose.yml up airflow-init

# Start the full stack
docker compose -f .devcontainer/docker-compose.yml up -d

# Install dbt packages (from the dbt project folder)
dbt deps
```

### 4. Configure the BigQuery connection in Airflow

Airflow auto-creates a `postgres_source` connection from environment variables, but the BigQuery connection must be added manually after the webserver starts:

1. Admin → Connections → new connection, ID `bigquery_default`
2. Connection type: Google Cloud
3. Point the service account key file path to its location inside the Airflow container
4. Set your GCP Project ID

### Running dbt

* **In development:** connect VS Code to the `dev_env` container and run `dbt debug` / `dbt run --target bigquery` in the integrated terminal
* **Orchestrated:** use the `airflow-dbt-python` provider in DAGs under `./dags`

## Directory Structure

```
.
├── .devcontainer/
│   ├── Dockerfile              # PySpark/dbt container build
│   ├── docker-compose.yml      # Defines all 5 services (dev, db, airflow, web, sched)
│   ├── devcontainer.json       # VS Code configuration
│   ├── requirements.txt        # Python libraries for dev_env
│   └── .env                    # Non-secret env vars/paths (gitignored template)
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
