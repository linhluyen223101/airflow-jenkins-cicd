from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

# Định nghĩa các tham số mặc định của DAG
default_args = {
    'owner': 'data_team',
    'depends_on_past': False,
    'start_date': datetime(2023, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Khởi tạo DAG
with DAG(
    dag_id='my_first_pipeline',
    default_args=default_args,
    description='A complex data pipeline that runs Spark',
    schedule_interval='@daily',  # Chạy hàng ngày
    catchup=False,
    tags=['spark', 'processing'],
) as dag:

    # Task 1: Kiểm tra kết nối Kafka
    check_kafka = BashOperator(
        task_id='check_kafka_connection',
        # Chạy lệnh kiểm tra Kafka (giả lập thành công)
        bash_command='echo "Kafka is OK"',
    )

    # Task 2: Chạy Job Spark Processing
    run_spark = BashOperator(
        task_id='execute_spark_script',
        # Chạy script Python (giả lập script của bạn)
        # Trong Airflow Docker, script này phải nằm trong /opt/airflow/dags/scripts/
        bash_command='echo "Running Spark on data...", sleep 5, echo "Done!"',
    )

    # Task 3: Gửi thông báo thành công
    send_notification = BashOperator(
        task_id='notify_success',
        bash_command='echo "Pipeline executed successfully!"',
    )

    

    # Thiết lập phụ thuộc (Dependency)
    check_kafka >> run_spark >> send_notification
