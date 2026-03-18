pipeline {
    agent any

    environment {
        AIRFLOW_DAGS_DIR = '/var/airflow_dags'
    }

    options {
        timestamps()
    }

    stages {
        stage('1. Checkout Code') {
            steps {
                echo '=== Kéo code mới nhất từ Git...'
                checkout scm
                sh 'pwd && ls -la'
            }
        }

        stage('2. Verify Project Structure') {
            steps {
                echo '=== Kiểm tra cấu trúc project...'
                sh '''
                    set -e

                    if [ ! -d dags ]; then
                        echo "❌ Không tìm thấy thư mục dags/"
                        exit 1
                    fi

                    if [ ! -f dags/my_dag.py ]; then
                        echo "❌ Không tìm thấy file dags/my_dag.py"
                        exit 1
                    fi

                    echo "✅ Cấu trúc cơ bản hợp lệ"
                    echo "--- Danh sách file trong dags/ ---"
                    ls -la dags || true

                    if [ -d scripts ]; then
                        echo "--- Danh sách file trong scripts/ ---"
                        ls -la scripts || true
                    else
                        echo "ℹ️ Không có thư mục scripts/, sẽ bỏ qua bước deploy scripts"
                    fi
                '''
            }
        }

        stage('3. Cleanup') {
            steps {
                echo '=== Dọn dẹp file rác...'
                sh '''
                    set -e
                    find . -name "*.pyc" -delete
                    find . -type d -name "__pycache__" -exec rm -rf {} +
                    echo "✅ Cleanup xong"
                '''
            }
        }

        stage('4. Python Syntax Check') {
            steps {
                echo '=== Kiểm tra cú pháp Python...'
                sh '''
                    set -e

                    if ! command -v python3 >/dev/null 2>&1; then
                        echo "❌ python3 chưa được cài trên Jenkins agent"
                        exit 1
                    fi

                    PY_FILES="dags/my_dag.py"

                    if [ -d scripts ]; then
                        for f in scripts/*.py; do
                            if [ -f "$f" ]; then
                                PY_FILES="$PY_FILES $f"
                            fi
                        done
                    fi

                    echo "Các file sẽ được kiểm tra:"
                    for f in $PY_FILES; do
                        echo " - $f"
                    done

                    python3 -m py_compile $PY_FILES
                    echo "✅ Python syntax check passed"
                '''
            }
        }

        stage('5. Deploy to Airflow') {
            steps {
                echo '=== Đồng bộ DAGs sang Airflow...'
                sh '''
                    set -e

                    mkdir -p "$AIRFLOW_DAGS_DIR"
                    cp -R dags/. "$AIRFLOW_DAGS_DIR/"

                    if [ -d scripts ]; then
                        mkdir -p "$AIRFLOW_DAGS_DIR/scripts"
                        cp -R scripts/. "$AIRFLOW_DAGS_DIR/scripts/"
                        echo "✅ Đã copy scripts/"
                    else
                        echo "ℹ️ Không có scripts/, bỏ qua copy scripts"
                    fi

                    echo "✅ Deploy hoàn tất"
                    echo "--- Nội dung thư mục Airflow DAGs ---"
                    ls -la "$AIRFLOW_DAGS_DIR" || true
                '''
            }
        }
    }

    post {
        success {
            echo '✅ Tuyệt vời! Code đã được đẩy lên Airflow thành công.'
        }
        failure {
            echo '❌ Pipeline thất bại. Kiểm tra log để xác định bước bị lỗi.'
        }
        always {
            echo '=== Pipeline kết thúc ==='
        }
    }
}