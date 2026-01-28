# Proyecto Django - Registro de Usuarios

Este proyecto implementa un formulario de registro de usuarios usando Django y PostgreSQL.

## Evidencias

### Formulario funcionando
![Formulario](screenshots/formulario.png)

### Registro en base de datos PostgreSQL
![Base de datos](screenshots/base_datos.png)


## Funcionalidades
- Registro de usuarios mediante formulario
- Validación de campo obligatorio
- Almacenamiento en base de datos PostgreSQL
- Listado de usuarios registrados
- Estilos con CSS

## Requisitos
- Python 3
- Django
- PostgreSQL

## Cómo ejecutar el proyecto

1. Clonar el repositorio
2. Crear y activar un entorno virtual
3. Instalar dependencias
4. Ejecutar migraciones
5. Ejecutar el servidor

python manage.py makemigrations

python manage.py migrate

python manage.py runserver

Abrir en el navegador:
http://127.0.0.1:8000/
