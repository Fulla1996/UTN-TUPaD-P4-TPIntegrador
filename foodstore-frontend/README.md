# Food Store - Frontend

**Proyecto:** Food Store  
**Asignatura:** Programación IV  
**Trabajo:** Integrador
**Alumno:** Fulladoza, Pablo


Aplicación web de Food Store desarrollada con **React, TypeScript, Vite y Tailwind CSS 4**. Consume la API REST del backend para ofrecer el catálogo, el carrito de compras, la gestión de pedidos y las funcionalidades administrativas.

## 1. Tecnologías

### Dependencias principales

- **React 19:** construcción de interfaces mediante componentes.
- **TypeScript:** tipado estático.
- **Vite:** servidor de desarrollo y herramienta de compilación.
- **Tailwind CSS 4:** estilos mediante clases de utilidad.
- **React Router:** navegación y protección de rutas.
- **Axios:** comunicación HTTP con el backend.
- **TanStack Query:** consultas, mutaciones y caché de datos remotos.
- **TanStack Form:** administración de formularios.
- **TanStack Table:** tablas con ordenamiento y paginación.
- **Zustand:** estado global de autenticación, carrito, tema y notificaciones.

## 2. Requisitos previos

- Node.js compatible con la versión de Vite declarada en `package.json`.
- pnpm.
- Backend de Food Store iniciado y accesible.

El backend se ejecuta normalmente en `http://localhost:8000` y expone la API bajo el prefijo `/api/v1`.

## 3. Instalación

Desde una terminal, ubicarse en el directorio `foodstore-frontend` e instalar las dependencias:

```bash
pnpm install
```

## 4. Variables de entorno

En la raíz del frontend se encuentra `.env.example`. Crear un archivo `.env` en esa misma ubicación y configurar la URL base de la API:

```env
VITE_API_URL=http://localhost:8000/api/v1
```

La variable `VITE_API_URL` se utiliza en la instancia centralizada de Axios (`src/shared/api/axiosInstance.ts`). Las solicitudes incluyen credenciales mediante `withCredentials: true`, para permitir el uso de las cookies de autenticación.

Si se modifica el archivo `.env` mientras Vite está ejecutándose, reiniciar el servidor de desarrollo.

**Importante:** las variables `VITE_*` se exponen en el código del frontend. No almacenar secretos, contraseñas ni claves privadas en ellas.

## 5. Ejecución

Iniciar el servidor de desarrollo:

```bash
pnpm dev
```

Vite mostrará la dirección local en la terminal. Por defecto suele ser:

```text
http://localhost:5173
```

El backend debe estar iniciado y configurado para aceptar solicitudes CORS desde el origen del frontend, incluyendo credenciales.

## 6. Scripts disponibles

| Comando | Descripción |
|---|---|
| `pnpm dev` | Inicia el servidor de desarrollo de Vite. |
| `pnpm build` | Ejecuta la verificación de TypeScript y genera la compilación de producción. |
| `pnpm preview` | Sirve localmente la compilación generada para previsualizarla. |

La compilación de producción se genera dentro de `dist/`.

## 7. Funcionalidades

### Catálogo de productos

- Listado de productos disponibles.
- Búsqueda y filtrado por categoría.
- Paginación de resultados.
- Visualización del detalle de cada producto.
- Incorporación de productos al carrito.

### Carrito y pedidos

- Visualización de los productos agregados al carrito.
- Modificación de cantidades y eliminación de productos.
- Persistencia del carrito por usuario mediante Zustand y su middleware `persist`.
- Sincronización de la información del carrito con los datos actuales de los productos.
- Confirmación de compra mediante el flujo de checkout.
- Consulta de los pedidos del usuario autenticado.

### Autenticación y autorización

- Registro de usuarios.
- Inicio y cierre de sesión.
- Verificación de la sesión existente.
- Rutas protegidas para usuarios autenticados.
- Restricción de las rutas administrativas a usuarios con rol `admin`.
- Página de acceso no autorizado.

La autenticación se realiza mediante una cookie JWT HttpOnly administrada por el navegador. El frontend no necesita leer ni almacenar directamente el token.

### Administración

Las rutas administrativas incluyen:

- Panel principal con resumen de pedidos.
- Administración de categorías.
- Administración de productos.
- Administración de usuarios.
- Consulta y gestión de pedidos.

Las restricciones de interfaz mejoran la experiencia de uso, pero la autorización efectiva de cada operación también es validada por el backend.

## 8. Rutas de la aplicación

Las rutas principales se definen en `src/routes/AppRouter.tsx`.

| Ruta | Acceso | Funcionalidad |
|---|---|---|
| `/login` | Público | Inicio de sesión. |
| `/register` | Público | Registro de usuario. |
| `/unauthorized` | Público | Acceso no autorizado. |
| `/` | Autenticado | Catálogo de productos. |
| `/productos/:productoId` | Autenticado | Detalle de producto. |
| `/carrito` | Autenticado | Carrito de compras y acceso al checkout. |
| `/mis-pedidos` | Autenticado | Pedidos del usuario. |
| `/admin` | Administrador | Dashboard administrativo. |
| `/admin/usuarios` | Administrador | Administración de usuarios. |
| `/admin/categorias` | Administrador | Administración de categorías. |
| `/admin/productos` | Administrador | Administración de productos. |
| `/admin/pedidos` | Administrador | Consulta de pedidos. |

## 9. Estructura del proyecto

El código se organiza por funcionalidades (*Feature-Based Architecture*), separando los elementos compartidos de los específicos de cada módulo.

```text
foodstore-frontend/
├── public/
├── src/
│   ├── assets/
│   ├── features/
│   │   ├── auth/
│   │   ├── categorias/
│   │   ├── dashboard/
│   │   ├── pedidos/
│   │   ├── productos/
│   │   └── usuarios/
│   ├── routes/
│   ├── shared/
│   │   ├── api/
│   │   ├── components/
│   │   ├── hooks/
│   │   ├── layout/
│   │   └── ui/
│   ├── store/
│   ├── App.tsx
│   ├── index.css
│   └── main.tsx
├── .env.example
├── index.html
├── package.json
├── pnpm-lock.yaml
├── tsconfig.json
└── vite.config.ts
```

### `features/`

Cada módulo agrupa los componentes, páginas, hooks, servicios y tipos que corresponden a su responsabilidad:

- **auth:** registro, inicio de sesión y estado de autenticación.
- **categorias:** consulta y administración de categorías.
- **dashboard:** panel y tarjetas de resumen administrativo.
- **pedidos:** carrito, checkout, consulta de pedidos y operaciones relacionadas.
- **productos:** catálogo público, detalle y administración de productos.
- **usuarios:** listado y administración de usuarios.

### `routes/`

Contiene la definición de rutas de React Router y los componentes encargados de protegerlas según la sesión y los roles.

### `shared/`

Contiene recursos reutilizables:

- `api/`: instancia de Axios, configuración de React Query, manejo de errores e interceptores.
- `components/`: componentes generales de interfaz, navegación, paginación y estados de carga/error/vacío.
- `hooks/`: hooks compartidos, como `useDebounce`.
- `layout/`: estructuras visuales para el catálogo y el área administrativa.
- `ui/`: componentes visuales reutilizables, como tarjetas, badges y modales.

### `store/`

Contiene stores globales implementados con Zustand:

- `authStore`: estado y acciones de autenticación.
- `cartStore`: carrito de compras.
- `notificationStore`: notificaciones globales.
- `themeStore`: preferencia de tema visual.

## 10. Comunicación con el backend

La instancia de Axios se encuentra en `src/shared/api/axiosInstance.ts` y utiliza la variable `VITE_API_URL` como `baseURL`. La opción `withCredentials: true` permite enviar y recibir cookies en las solicitudes.

Los servicios de cada funcionalidad encapsulan las peticiones HTTP. Los hooks personalizados utilizan esos servicios y TanStack Query para administrar consultas, mutaciones e invalidación de caché.

Los interceptores se configuran desde `src/shared/api/setupInterceptors.ts` y centralizan el tratamiento de determinadas respuestas HTTP. El backend debe permitir el origen del frontend mediante CORS y habilitar credenciales.

## 11. Estado y datos

- **TanStack Query** administra los datos obtenidos del servidor, las consultas, las mutaciones y la caché.
- **Zustand** administra el estado global de la interfaz, la autenticación y el carrito.
- **React Router** controla la navegación y la protección de rutas.
- **TanStack Form** gestiona los formularios.
- **TanStack Table** permite construir tablas con funcionalidades de presentación y ordenamiento.

El estado remoto y el estado global de la interfaz se mantienen separados para evitar duplicar innecesariamente los datos que administra el backend.

## 12. Verificación y compilación

Generar la compilación de producción:

```bash
pnpm build
```

Para previsualizar la compilación:

```bash
pnpm preview
```

Los archivos generados por Vite se guardan en `dist/`. Este directorio es un resultado de compilación y no es necesario incluirlo en el control de versiones.
