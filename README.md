
# Inventario Express

Aplicacion web sencilla para la gestion y consulta de productos de inventario.

## Tecnologias utilizadas

- Python
- Flask
- Pytest
- Git y GitHub
- Jenkins
- Docker

## Funcionalidades

- Pagina principal del sistema.
- Endpoint /health para verificar el estado de la aplicacion.
- Endpoint /products para consultar los productos registrados.

## Instalacion

Instalar las dependencias:

    python -m pip install -r requirements.txt

## Ejecucion

Iniciar la aplicacion:

    python src/app.py

Abrir en el navegador:

    http://localhost:5000

## Endpoints

- GET /health
- GET /products

## Automatizacion

El proyecto sera utilizado para implementar un pipeline CI/CD
mediante Jenkins, con pruebas automatizadas, construccion
de imagen Docker y despliegue en un ambiente de pruebas.
