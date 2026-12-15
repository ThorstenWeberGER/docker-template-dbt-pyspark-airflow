"""Run the dbt project in dbt_tweber against PostgreSQL: seed, run, test.

Uses the airflow-dbt-python provider. Run `dbt deps` once in dev_env first
(see the README), so the dbt_utils package is in dbt_tweber/dbt_packages.
Trigger the DAG by hand from the Airflow UI; it has no schedule.
"""
import pendulum
from airflow import DAG
from airflow_dbt_python.operators.dbt import DbtRunOperator, DbtSeedOperator, DbtTestOperator

DBT_DIR = "/opt/airflow/dbt_tweber"
DBT_ARGS = {"project_dir": DBT_DIR, "profiles_dir": DBT_DIR, "target": "dev"}

with DAG(
    dag_id="dbt_pipeline",
    schedule=None,
    start_date=pendulum.datetime(2026, 1, 1, tz="UTC"),
    catchup=False,
    tags=["dbt"],
) as dag:
    seed = DbtSeedOperator(task_id="dbt_seed", **DBT_ARGS)
    run = DbtRunOperator(task_id="dbt_run", **DBT_ARGS)
    test = DbtTestOperator(task_id="dbt_test", **DBT_ARGS)

    seed >> run >> test
