pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'python -m pip install --upgrade pip'
                sh 'pip install selenium pytest html-testRunner webdriver-manager'
            }
        }

        stage('Run Selenium Tests') {
            steps {
                sh 'python run_selenium_tests.py'
            }
        }
    }

    post {
        always {
            publishHTML(target: [
                allowMissing: true,
                alwaysLinkToLastBuild: true,
                keepAll: true,
                reportDir: 'reports',
                reportFiles: 'selenium_report_*.html',
                reportName: 'Selenium HTML Report'
            ])
        }
    }
}
