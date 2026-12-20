from datetime import datetime

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG

with DAG(
    "daily_report",
    start_date=datetime(2026, 12, 18),
    schedule="@daily",
    catchup=True,
):
    BashOperator(
        task_id="report",
        bash_command="echo 'Отчёт за {{ ds }}'",
    )
