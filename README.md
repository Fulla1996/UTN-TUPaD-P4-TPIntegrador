# Food Store
**Proyecto:** Food Store

**Asignatura:** Programación IV

**Trabajo:** Integrador

**Alumno:** Fulladoza, Pablo

**Github:** https://github.com/Fulla1996/UTN-TUPaD-P4-TPIntegrador

**Link del video:** https://youtu.be/AJHXh2ivUk0

Aplicación web para la gestión y comercialización de productos de un local gastronómico. El proyecto fue desarrollado para **Programación IV** y está dividido en una API REST y una aplicación frontend.

## Contenido

- [`foodstore-backend/`](./foodstore-backend/README.md): API REST desarrollada con FastAPI y SQLModel.
- [`foodstore-frontend/`](./foodstore-frontend/README.md): aplicación web desarrollada con React, TypeScript y Vite.

## Funcionalidades principales

- Autenticación y registro de usuarios.
- Catálogo de productos con búsqueda, filtros y paginación.
- Consulta del detalle de un producto.
- Carrito de compras y confirmación de pedidos.
- Consulta de los pedidos del usuario autenticado.
- Panel administrativo con resumen de pedidos.
- Administración de categorías, productos, usuarios y pedidos.
- Control de acceso según el rol del usuario.

## Tecnologías

### Backend

- Python
- FastAPI
- SQLModel / SQLAlchemy
- PostgreSQL
- Psycopg
- JWT y cookies HttpOnly
- Repository y Unit of Work

### Frontend

- React
- TypeScript
- Vite
- Tailwind CSS 4
- React Router
- TanStack Query, Form y Table
- Axios
- Zustand

## Estructura del repositorio

```text
Food-Store/
├── foodstore-backend/
│   ├── app/
│   ├── tests/
│   ├── .env.example
│   ├── requirements.txt
│   └── README.md
│
├── foodstore-frontend/
│   ├── public/
│   ├── src/
│   ├── .env.example
│   ├── package.json
│   └── README.md
│
└── README.md
```

## Requisitos previos

- Python 3.10 o superior.
- Node.js compatible con la versión de Vite declarada en `foodstore-frontend/package.json`.
- pnpm.
- PostgreSQL, instalado localmente o ejecutado mediante Docker.

## Puesta en marcha

El backend y el frontend se ejecutan en terminales independientes. Primero debe iniciarse PostgreSQL y luego el backend; finalmente se inicia el frontend.

### 1. Backend

Desde la raíz del repositorio:

```bash
cd foodstore-backend
python -m venv .venv
```

Activar el entorno virtual:

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Configurar las variables de entorno. Copiar `foodstore-backend/.env.example` como `.env` dentro de `foodstore-backend/` y revisar los valores de conexión y credenciales. No compartir ni versionar el archivo `.env` real.

Con PostgreSQL iniciado, ejecutar la carga inicial de datos:

```bash
python -m app.db.seed
```

Iniciar la API:

```bash
fastapi dev app/main.py
```

La API queda disponible en `http://127.0.0.1:8000` y su documentación interactiva en `http://127.0.0.1:8000/docs`.

> Para conocer en detalle la configuración de PostgreSQL, las variables de entorno, el seed y los endpoints, consultar [`foodstore-backend/README.md`](./foodstore-backend/README.md).

### 2. Frontend

En otra terminal, desde la raíz del repositorio:

```bash
cd foodstore-frontend
pnpm install
```

Crear el archivo `.env` a partir de `.env.example` y verificar que `VITE_API_URL` apunte a la URL base de la API, incluyendo el prefijo `/api/v1`:

```env
VITE_API_URL=http://localhost:8000/api/v1
```

Iniciar el servidor de desarrollo:

```bash
pnpm dev
```

Vite informa en la terminal la dirección local; normalmente es `http://localhost:5173`.

> Para conocer los scripts disponibles, la estructura interna y las herramientas del frontend, consultar [`foodstore-frontend/README.md`](./foodstore-frontend/README.md).

## Configuración y seguridad

- El backend utiliza variables de entorno para la conexión a la base de datos y la configuración de seguridad.
- El frontend utiliza `VITE_API_URL` para definir la URL de la API.
- Las variables cuyo nombre comienza con `VITE_` quedan incluidas en el bundle del cliente. No deben contener contraseñas, claves privadas ni secretos.
- La autenticación utiliza cookies HttpOnly. El frontend configura Axios con `withCredentials: true`.
- El backend debe permitir mediante CORS el origen desde el que se ejecuta el frontend y el envío de credenciales.
- El archivo `.env` real no debe incluirse en el repositorio.

## Verificación del frontend

Desde `foodstore-frontend/`:

```bash
pnpm build
```

## Pruebas de la API

El backend contiene solicitudes HTTP de prueba en `foodstore-backend/tests/`. Pueden ejecutarse desde Visual Studio Code mediante la extensión REST Client, con la API y PostgreSQL en funcionamiento. Consultar el README del backend para el detalle de los archivos y el orden de ejecución.

## Notas

- Ejecutar el seed después de configurar PostgreSQL y antes del primer uso de la aplicación, según las instrucciones del README del backend.
- Mantener el backend y el frontend ejecutándose mientras se utiliza la aplicación en desarrollo.
- No es necesario versionar `node_modules/`, `dist/`, `.venv/` ni archivos `.env`.
