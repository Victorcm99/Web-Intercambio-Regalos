# Intercambio de Regalos

Aplicacion web para organizar un intercambio de regalos familiar. Cada participante se registra con su nombre y contrasena, y despues del sorteo puede consultar de forma privada a quien le toca regalar.

El proyecto incluye un panel de administrador para ver participantes, eliminar registros, reiniciar el intercambio y ejecutar el sorteo.

## Caracteristicas

- Registro de participantes con nombre y contrasena.
- Consulta privada del destinatario asignado.
- Panel de administrador para gestionar participantes.
- Sorteo automatico entre usuarios registrados.
- Backend con FastAPI y SQLAlchemy.
- Base de datos SQLite.
- Frontend estatico con HTML, CSS y JavaScript.
- Configuracion lista para ejecutarse localmente o con Docker.

## Estructura del proyecto

```text
.
+-- app/
|   +-- static/
|   |   +-- admin.html
|   |   +-- index.html
|   |   +-- script.js
|   |   +-- style.css
|   +-- __init__.py
|   +-- config.py
|   +-- crud.py
|   +-- database.py
|   +-- main.py
|   +-- models.py
|   +-- schemas.py
|   +-- utils.py
+-- data/
|   +-- database.db
+-- Dockerfile
+-- requirements.txt
+-- README.md
```

## Requisitos

- Python 3.10 o superior
- pip
- Opcional: Docker

## Instalacion local

1. Clonar el repositorio:

```bash
git clone <URL_DEL_REPOSITORIO>
cd Back_Intercambio
```

2. Crear y activar un entorno virtual:

```bash
python -m venv .venv
```

En Windows:

```bash
.venv\Scripts\activate
```

En macOS o Linux:

```bash
source .venv/bin/activate
```

3. Instalar dependencias:

```bash
pip install -r requirements.txt
```

4. Crear un archivo `.env` en la raiz del proyecto:

```env
ADMIN_PASSWORD=tu_contrasena_de_admin
```

## Ejecucion local

Iniciar el servidor con Uvicorn:

```bash
uvicorn app.main:app --reload
```

Abrir la aplicacion en el navegador:

- Pagina principal: `http://127.0.0.1:8000/static/index.html`
- Panel de administrador: `http://127.0.0.1:8000/static/admin.html`
- Documentacion de la API: `http://127.0.0.1:8000/docs`

## Ejecucion con Docker

Construir la imagen:

```bash
docker build -t intercambio-regalos .
```

Ejecutar el contenedor:

```bash
docker run -p 8000:8000 --env-file .env intercambio-regalos
```

Despues abre `http://127.0.0.1:8000/static/index.html`.

## Notas para GitHub

- No subas archivos sensibles como `.env`.
- La base de datos SQLite puede generarse localmente al ejecutar la aplicacion.
- Revisa que `.gitignore` excluya archivos temporales, entornos virtuales y credenciales.
