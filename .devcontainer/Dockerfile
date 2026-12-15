# dev_env: Python, PySpark and dbt in one container, the VS Code Dev Container target.
FROM python:3.11-slim-bookworm

# Java runs Spark; procps gives Spark's scripts `ps`; git lets dbt deps fetch git packages.
RUN apt-get update \
    && apt-get install -y --no-install-recommends openjdk-17-jre-headless procps git \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# Work as a non-root user. UID 1000 matches the first user on most Linux hosts,
# so files dbt writes into the mounted project stay editable on the host.
RUN useradd --create-home --uid 1000 dev
USER dev
WORKDIR /workspace
