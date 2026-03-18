pipeline {
    agent any

    environment {
        // Đường dẫn thư mục dùng chung trong container Jenkins
        AIRFLOW_DAGS_PATH = '/var/airflow_dags' 
    }

    stages {
        stage('1. Checkout Code') {
            steps {
                echo '=== Kéo code mới nhất từ Git...'
                checkout scm
            }
        }

        stage('2. Linting & Cleanup') {
            steps {
                echo '=== Kiểm tra cú pháp và dọn dẹp file rác...'
                // Xóa các file cache python (__pycache__) để tránh copy sang Airflow
                sh 'find . -name "*.pyc" -delete'
                sh 'find . -name "__pycache__" -delete'
                
                // Kiểm tra cú pháp toàn bộ file trong dags và scripts
                sh 'python3 -m py_compile dags/*.py scripts/*.py'
            }
        }

        stage('3. Deploy to Airflow') {
            steps {
                echo '=== Đang đồng bộ hóa DAGs sang Airflow...'
                
                # SỬA Ở ĐÂY: Dùng dấu chấm (.) để copy toàn bộ nội dung trong dags/ 
                # sang thư mục đích mà không cần quan tâm tên file là gì.
                sh 'cp -R dags/. ${AIRFLOW_DAGS_PATH}/'
                
                # Nếu bạn có folder scripts, hãy tạo và copy nó luôn
                sh 'mkdir -p ${AIRFLOW_DAGS_PATH}/scripts'
                sh 'cp -R scripts/. ${AIRFLOW_DAGS_PATH}/scripts/'
                
                echo 'Đã cập nhật toàn bộ hệ thống DAG thành công!'
            }
        }
    }

    post {
        success {
            echo '✅ Tuyệt vời! Code đã được đẩy lên Airflow.'
        }
        failure {
            echo '❌ Lỗi rồi! Hãy kiểm tra lại Console Output để xem lỗi ở đâu.'
        }
    }
}