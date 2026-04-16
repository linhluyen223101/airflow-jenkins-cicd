from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="demo_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["jenkins", "git", "cicd"],
) as dag:

    task_1 = BashOperator(
        task_id="print_start",
        bash_command="echo 'Airflow DAG deployed from Jenkins successfully!'"
    )

    task_2 = BashOperator(
        task_id="show_date",
        bash_command="date"
    )

    task_1 >> task_2
