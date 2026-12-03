
pipeline {

    // Run on an available Jenkins agent
    agent any

    // Define pipeline stages
    stages {

        // Stage 1: Create Python virtual environment
        stage('Setup Environment') {
            steps {
                sh 'python3 -m venv .venv'
            }
        }

        // Stage 2: Install pytest
        stage('Install Dependencies') {
            steps {
                sh '.venv/bin/python -m pip install -r requirements.txt'
            }
        }

        // Stage 3: Execute Python test cases
        stage('Run Tests') {
            steps {
                sh 'mkdir -p reports'
                sh '.venv/bin/python -m pytest -v tests/ --junitxml=reports/result.xml'
            }
        }
    }

    // Publish test report
    post {

        // Publish report even if tests fail
        always {
            junit 'reports/result.xml'
        }

        // Display success message
        success {
            echo 'All test cases passed'
        }

        // Display failure message
        failure {
            echo 'Some test cases failed'
        }
    }
}
