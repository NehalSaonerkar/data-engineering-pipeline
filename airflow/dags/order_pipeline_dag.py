from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    "owner": "nehal",
    "start_date": datetime(2025, 1, 1),
    "retries": 1
}

with DAG(
    dag_id="ecommerce_order_pipeline",
    default_args=default_args,
    schedule_interval=None,
    catchup=False,
    tags=["spark", "hive", "hdfs"]
) as dag:

    check_raw_data = BashOperator(
        task_id="check_raw_data",
        bash_command="hdfs dfs -test -e /data/raw/orders.csv"
    )

    run_spark_job = BashOperator(
        task_id="run_spark_transformation",
        bash_command="""
        spark-submit \
        /home/nehal/data-engineering-project/spark/order_classification.py
        """
    )

    pipeline_done = BashOperator(
        task_id="pipeline_success",
        bash_command="echo 'Pipeline completed successfully'"
    )

    check_raw_data >> run_spark_job >> pipeline_done

