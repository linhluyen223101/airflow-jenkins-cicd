pipeline {
    agent any

    environment {
        AIRFLOW_DAGS_DIR = "/root/airflow/dags"
        DEPLOY_DIR = "/tmp/airflow_deploy"
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/luyen3112/test_jenkin.git',
                credentialsId: 'github-token-luyen'
            }
        }

        stage('Validate DAG syntax') {
            steps {
                sh '''
                    python3 -m py_compile dags/*.py
                '''
            }
        }

        stage('Deploy DAGs to Airflow') {
            steps {
                sh '''
                    mkdir -p ${DEPLOY_DIR}
                    cp -r dags/* ${DEPLOY_DIR}/
                    cp -r ${DEPLOY_DIR}/* ${AIRFLOW_DAGS_DIR}/
                    chmod 644 ${AIRFLOW_DAGS_DIR}/*.py || true
                '''
            }
        }

        stage('List deployed files') {
            steps {
                sh '''
                    echo "DAGs in Airflow folder:"
                    ls -l ${AIRFLOW_DAGS_DIR}
                '''
            }
        }
    }

    post {
        success {
            echo 'Deploy DAG to Airflow success'
        }
        failure {
            echo 'Deploy failed'
        }
    }
}
