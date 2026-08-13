from datetime import datetime, timedelta
from src.tasks.data_quality_task import run as data_quality_task
from airflow import DAG
from airflow.operators.python import PythonOperator
from src.tasks.analytics_task import run as analytics_task
from src.tasks.extract_task import run as extract_task
from src.tasks.transform_task import run as transform_task
from src.tasks.database_task import run as database_task
from src.tasks.load_task import run as load_task
from src.tasks.gold_task import run as gold_task

default_args = {
    "owner": "willams",
    "depends_on_past": False,
    "retries": 2,
    "retry_delay": timedelta(minutes=1),
    "execution_timeout": timedelta(minutes=10),
}


with DAG(
    dag_id="weather_pipeline",
    description="Weather Data Engineering Pipeline",
    default_args=default_args,
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["weather", "data-engineering"],
) as dag:

    extract = PythonOperator(
        task_id="extract_weather",
        python_callable=extract_task,
        retries=2,
    )

    transform = PythonOperator(
        task_id="transform_weather",
        python_callable=transform_task,
    )

    database = PythonOperator(
        task_id="create_database",
        python_callable=database_task,
    )

    load = PythonOperator(
        task_id="load_postgres",
        python_callable=load_task,
    )

    data_quality = PythonOperator(
        task_id="check_data_quality",
        python_callable=data_quality_task,
    )
    
    gold = PythonOperator(
        task_id="build_gold_layer",
        python_callable=gold_task,
    )
    analytics = PythonOperator(
        task_id="build_analytics_layer",
        python_callable=analytics_task,
    )

    extract >> transform >> database >> load >> data_quality >> gold >> analytics