"""Check that Spark runs in dev_env: read the dbt seed and count orders per status.

Run in the dev_env terminal:  python code/spark_smoke_test.py
While it runs, the Spark UI is at http://localhost:4040.
"""
from pathlib import Path

from pyspark.sql import SparkSession

SEED = Path(__file__).resolve().parents[1] / "dbt_tweber" / "seeds" / "raw_orders.csv"

spark = SparkSession.builder.appName("smoke-test").master("local[*]").getOrCreate()
orders = spark.read.csv(str(SEED), header=True, inferSchema=True)
orders.groupBy("status").count().orderBy("status").show()
spark.stop()
