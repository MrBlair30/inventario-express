
pipeline {
    agent any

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

        
        stage('Despliegue simulado') {
            steps {
                sh '''
                    docker rm -f inventario-express-test || true

                    docker run -d \
                        --name inventario-express-test \
                        -p 5002:5000 \
                        inventario-express:latest

                    echo "Esperando que la aplicacion inicie..."

                    sleep 5

                    CONTAINER_IP=$(docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' inventario-express-test)

                    echo "IP del contenedor: $CONTAINER_IP"

                    python3 -c "import urllib.request; r=urllib.request.urlopen('http://${CONTAINER_IP}:5000/health',timeout=10); print(r.read().decode()); assert r.status == 200"

                    echo "Despliegue realizado correctamente en ambiente de pruebas"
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
