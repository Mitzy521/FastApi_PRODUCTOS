- FASTAPI

Este es un proyecto de práctica desarrollado con FastAPI para la gestión de productos, integrando una base de datos Mysql a través de XAMPP

- Tecnologías Utilizadas

Python
FastAPI: Framework web moderno y rápido.
MySQL: Sistema de gestión de bases de datos (vía XAMPP).
Uvicorn: Servidor ASGI para ejecutar la aplicación.
Pydantic: Validación de datos mediante modelos.
mysql-connector-python: Driver para la conexión con MySQL.

- Requisitos Previos

Python 3.10+
Entorno virtual activo
Dependencias: FastAPI, Uvicorn, Pytest
XAMPP (Activar Apache y MySQL)

- Instalación y Configuración

Clonar el repositorio git clone 

Crear y activar el entorno virtual :Windows python -m venv venv venv\Scripts\activate

Instalar dependencias pip install -r requierements.txt

Configurar la base de datos Abre XAMPP y activa los modulos (Apache, MySQL) Abre en el buscador http://localhost/phpmyadmin Crea una base de datos llamada "fastapi_python"

Ejecutar la API uvicorn app.main:app --reload

- Endopoints

 Método-------Endpoint----------Descripción 
- Get        /products           Obtiene la lista de todos los productos.
- POST       /products           Crea un nuevo productos.
- GET        /products/{id}      Obtiene un productos específico por su ID.
- PUT        /products/{id}      Actualiza los datos de un producto.
- DELETE     /products/{id}      Elimina un producto.


Mitzy Yuridia Cu Chén