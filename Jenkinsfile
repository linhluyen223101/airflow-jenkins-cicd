pipeline {
    agent any

    environment {
        // Địa chỉ IP của máy VMware Airflow
        VM_IP = "192.168.64.130" // <<< THAY IP MÁY VMWARE CỦA BẠN VÀO ĐÂY
        AIRFLOW_DAGS_DIR = "/root/airflow/dags"
        DEPLOY_DIR = "/tmp/airflow_deploy"
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', 
                    url: 'https://github.com/luyen3112/airflow-jenkins-cicd.git',
                    credentialsId: 'luyenda_token_new'
            }
        }

        stage('Validate DAG syntax') {
            steps {
                sh 'python3 -m py_compile dags/*.py'
            }
        }

        stage('Deploy DAGs to Airflow (via SSH)') {
            steps {
                // Sử dụng block withCredentials để bảo mật pass
                withCredentials([usernamePassword(credentialsId: 'vmware-airflow-ssh', 
                                 passwordVariable: 'VM_PASS', 
                                 usernameVariable: 'VM_USER')]) {
                    sh """
                        # Gửi file từ Jenkins sang máy VMware dùng SCP
                        # Cần cài sshpass trong Docker Jenkins để lệnh này chạy được
                        sshpass -p "${VM_PASS}" scp -o StrictHostKeyChecking=no dags/*.py ${VM_USER}@${VM_IP}:${AIRFLOW_DAGS_DIR}/
                    """
                }
            }
        }

        stage('List deployed files on Remote VM') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'vmware-airflow-ssh', 
                                 passwordVariable: 'VM_PASS', 
                                 usernameVariable: 'VM_USER')]) {
                    sh """
                        echo "Checking DAGs on VMware machine:"
                        sshpass -p "${VM_PASS}" ssh -o StrictHostKeyChecking=no ${VM_USER}@${VM_IP} "ls -l ${AIRFLOW_DAGS_DIR}"
                    """
                }
            }
        }
    }

    post {
        success {
            echo 'Deploy DAG to VMware Airflow success'
        }
        failure {
            echo 'Deploy failed'
        }
    }
}
