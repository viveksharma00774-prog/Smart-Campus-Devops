
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Downloading project from GitHub'
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Smart Campus Docker image'
                sh 'docker build -t smart-campus:${BUILD_NUMBER} .'
            }
        }

        stage('Run Tests') {
            steps {
                echo 'Running automated tests'
                sh 'docker run --rm smart-campus:${BUILD_NUMBER} pytest -v'
            }
        }

        stage('Deploy Application') {
            steps {
                echo 'Deploying Smart Campus'

                sh '''
                    docker rm -f smart-campus-container || true

                    docker run -d \
                    --name smart-campus-container \
                    --restart unless-stopped \
                    -p 5001:5000 \
                    smart-campus:${BUILD_NUMBER}
                '''
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: Smart Campus deployed!'
        }

        failure {
            echo 'FAILED: Check Jenkins console output.'
        }
    }
}
