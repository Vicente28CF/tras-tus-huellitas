# Tras tus Huellitas

Plataforma web para ayudar a que las mascotas perdidas, encontradas o en adopción de Zacoalco de Torres, Jalisco, regresen con su familia o encuentren un hogar.

## Stack

- **API:** Python 3.12, [FastAPI](https://fastapi.tiangolo.com/) y Pydantic.
- **Frontend:** HTML, Tailwind CSS y JavaScript (por ahora una página estática servida por FastAPI).
- **Base de datos:** PostgreSQL (se integrará en los siguientes sprints).
- **Pruebas:** pytest (se integrarán en los siguientes sprints).
- **Despliegue:** [Vercel](https://vercel.com/), runtime de Python.

## Estado

En construcción (sprint 1: base del proyecto y flujo de trabajo).

- `GET /` muestra la página principal con el nombre del proyecto.
- La API todavía no tiene rutas de negocio ni base de datos.

## Desarrollo local

Requisitos: Python 3.11 o superior (Vercel usa 3.12, según `.python-version`) y Git. Todos los comandos se ejecutan desde la raíz del repositorio.

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn main:app --reload
```

### Windows (Git Bash)

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
uvicorn main:app --reload
```

### Windows (PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn main:app --reload
```

Cada vez que abras una terminal nueva solo necesitas activar el entorno virtual otra vez.

- Página principal: http://127.0.0.1:8000
- Documentación interactiva (Swagger UI): http://127.0.0.1:8000/docs

La página carga Tailwind mediante su Play CDN (solo para desarrollo), así que necesita conexión a internet para verse con estilos. Si cambias el HTML, basta con recargar el navegador; si cambias Python, `uvicorn --reload` reinicia la API automáticamente.

## Estructura

- `main.py`: aplicación de FastAPI. Por ahora sirve la página principal; aquí se agregan las rutas de la API.
- `frontend/index.html`: página principal (HTML + Tailwind).
- `requirements.txt`: dependencias de Python con versiones fijas.
- `.python-version`: versión de Python configurada para Vercel (3.12).
- `CONTRIBUTING.md`: guía de trabajo del equipo (ramas, commits, Pull Requests y comandos de Git).

## Flujo de trabajo

`issue -> rama -> código -> Pull Request -> revisión -> merge -> despliegue`

Hay dos ramas permanentes: `main` (versión estable; todo cambio entra por Pull Request con al menos una aprobación) y `develop` (integración del trabajo diario). Antes de empezar una tarea, lee [CONTRIBUTING.md](CONTRIBUTING.md).

## Licencia

MIT. Ver [LICENSE](LICENSE).
