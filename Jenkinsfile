pipeline {
    agent {
            docker { image 'python:3.9-slim' } // Jenkins sẽ tự pull image python về để chạy
        }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Run Login Test') {
            steps {
                script {
                    // Chạy file python và bắt lấy output
                    def output = sh(script: "python3 main.py", returnStdout: true).trim()
                    
                    echo "Output nhận được: ${output}"

                    if (output == "2") {
                        echo "Code OK! Kết quả khớp với mong đợi."
                    } else {
                        error "Code NOT OK! Output là ${output}, mong đợi là 2."
                    }
                }
            }
        }
    }
}
