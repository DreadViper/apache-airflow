from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def task1():
    print("Task 1 executed")

def task2():
    print("Task 2 executed")

with DAG(
    dag_id="my_first_dag",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False
) as dag:

    t1 = PythonOperator(
        task_id="task_1",
        python_callable=task1
    )

    t2 = PythonOperator(
        task_id="task_2",
        python_callable=task2
    )

    from airflow.operators.bash import BashOperator

    t3 = BashOperator(
        task_id="list_files",
        bash_command="ls -l"
    )

    t1 >> t2 >> t3