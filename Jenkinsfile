pipeline {
    agent any

    environment {
        DJANGO_SETTINGS_MODULE = 'config.settings'
        DJANGO_DEBUG = 'False'
        DJANGO_SECRET_KEY = 'jenkins-secret-key'
        DJANGO_ALLOWED_HOSTS = 'localhost,127.0.0.1'
        DJANGO_USE_POSTGRES = 'False'
    }

    stages {
        stage('Install') {
            steps {
                sh 'python -m pip install --upgrade pip'
                sh 'pip install -r requirements.txt'
            }
        }

        stage('Test') {
            steps {
                sh 'python manage.py test'
            }
        }

        stage('Build Image') {
            steps {
                sh 'docker build -t web_app_demo:latest .'
            }
        }
    }
}