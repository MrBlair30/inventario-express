pipeline {
    agent any

    triggers {
        pollSCM('H/2 * * * *')
    }

    options {
        disableConcurrentBuilds()
    }

    stages {
        stage('Validacion del codigo') {
            steps {
                echo 'Validando estructura del proyecto...'
                sh '''
                    test -f src/app.py
                    test -f requirements.txt
                    test -f tests/test_app.py
                    test -f Dockerfile
                    test -f README.md

                    python3 --version
                    git --version
                    docker version

                    echo "Validacion completada"
                '''
            }
        }

        stage('Instalacion de dependencias') {
            steps {
                sh '''
                    python3 -m venv venv
                    ./venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Ejecucion de pruebas') {
            steps {
                sh '''
                    ./venv/bin/python -m pytest tests/ -v
                '''
            }
        }

        stage('Construccion del proyecto') {
            steps {
                sh '''
                    ./venv/bin/python -m compileall -q src
                    echo "Proyecto preparado correctamente"
                '''
            }
        }

        stage('Construccion de imagen Docker') {
            steps {
                sh '''
                    docker build -t inventario-express:latest .
                '''
            }
        }

        stage('Despliegue en AWS EC2') {
            steps {
                sh '''
                    if docker container inspect inventario-express > /dev/null 2>&1; then
                        docker rm -f inventario-express
                    fi

                    docker run -d \
                        --name inventario-express \
                        --restart unless-stopped \
                        -p 80:5000 \
                        inventario-express:latest

                    echo "Aplicacion desplegada en AWS EC2"
                '''
            }
        }

        stage('Verificacion del despliegue') {
            steps {
                sh '''
                    echo "Verificando disponibilidad..."

                    for i in $(seq 1 15); do
                        if curl -fsS http://127.0.0.1/health; then
                            curl -fsS http://127.0.0.1/products
                            curl -fsS http://127.0.0.1/ > /dev/null
                            echo "Aplicacion funcionando correctamente"
                            exit 0
                        fi

                        sleep 2
                    done

                    docker logs inventario-express
                    exit 1
                '''
            }
        }
    }

    post {
        success {
            echo 'Pipeline CI/CD completado correctamente'
        }

        failure {
            echo 'El pipeline fallo. Revisar los registros de ejecucion'
        }

        always {
            echo 'Proceso de automatizacion finalizado'
        }
    }
}
