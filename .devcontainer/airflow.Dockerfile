# Airflow webserver, scheduler and init: the official image plus dbt and the
# airflow-dbt-python provider. Airflow stays pinned so pip cannot upgrade it.
FROM apache/airflow:2.11.2-python3.11

RUN pip install --no-cache-dir \
    "apache-airflow==2.11.2" \
    "airflow-dbt-python==3.6.2" \
    "dbt-core==1.12.8" \
    "dbt-postgres==1.11.0" \
    "dbt-bigquery==1.12.5"
