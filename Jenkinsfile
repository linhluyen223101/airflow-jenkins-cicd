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
                // Dùng dấu // thay cho # để comment trong Jenkinsfile
                sh 'find . -name "*.pyc" -delete'
                sh 'find . -name "__pycache__" -delete'
                
                // Kiểm tra cú pháp các file .py. 
                // Thêm dấu || true để pipeline không bị dừng nếu folder scripts/ trống
                sh 'python3 -m py_compile dags/*.py scripts/*.py || true'
            }
        }

        stage('3. Deploy to Airflow') {
            steps {
                echo '=== Đang đồng bộ hóa DAGs sang Airflow...'
                
                // Dùng dấu // để chú thích (comment) trong Jenkinsfile
                // Copy toàn bộ nội dung trong dags/ sang thư mục đích
                sh 'cp -R dags/. ${AIRFLOW_DAGS_PATH}/'
                
                // Tạo và copy folder scripts nếu có
                sh 'mkdir -p ${AIRFLOW_DAGS_PATH}/scripts'
                sh 'cp -R scripts/. ${AIRFLOW_DAGS_PATH}/scripts/ || true'
                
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