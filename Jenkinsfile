pipeline {
    agent any

    options {
        skipDefaultCheckout()
    }

    environment {
        PYTHONUNBUFFERED = '1'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Prepare Python') {
            steps {
                bat '''
                @echo off
                echo --- Checking Python 3.12 Installation ---
                "C:\\Users\\Marilin\\AppData\\Local\\Programs\\Python\\Python312\\python.exe" --version || (echo "Python not found" & exit /b 1)

                echo --- Creating Virtual Environment ---
                "C:\\Users\\Marilin\\AppData\\Local\\Programs\\Python\\Python312\\python.exe" -m venv .venv

                echo --- Installing Dependencies ---
                ".venv\\Scripts\\python.exe" -m pip install --upgrade pip setuptools
                ".venv\\Scripts\\python.exe" -m pip install -r requirements.txt
                '''
            }
        }

        stage('Run Calculator Tests') {
            steps {
                bat '''
                @echo off
                echo --- Running Unit Tests ---
                ".venv\\Scripts\\python.exe" -m unittest test_calculator.py
                '''
            }
        }
    }

    post {
        always {
            echo 'Jenkins pipeline execution completed.'
        }
        success {
            echo 'All calculator tests passed successfully!'
        }
        failure {
            echo 'Calculator tests failed. Check console log for details.'
        }
    }
}