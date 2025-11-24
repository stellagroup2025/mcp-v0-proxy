# MCP v0.dev Proxy Server

Servidor MCP remoto con autenticación OAuth que actúa como proxy hacia la API de v0.dev. Permite usar v0.dev desde dispositivos móviles que solo soportan MCP remoto con OAuth.

## Características

- Autenticación OAuth (compatible con Auth0, Descope, etc.)
- Expone la tool `generate_ui` para generar código de UI
- Proxy seguro hacia la API de v0.dev
- Manejo de errores robusto
- Listo para desplegar en Railway

## Requisitos

- Python 3.10 o superior
- Cuenta en v0.dev con API Key
- Proveedor OAuth (Auth0, Descope, etc.)

---

## Instalación Local

### 1. Clonar el repositorio

```bash
cd mcp-v0-proxy
```

### 2. Crear entorno virtual

```bash
python -m venv venv
```

### 3. Activar entorno virtual

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 5. Configurar variables de entorno

Copia el archivo de ejemplo:

```bash
cp .env.example .env
```

Edita `.env` con tus valores reales (ver sección CONFIGURACIÓN OAUTH más abajo).

### 6. Ejecutar el servidor

```bash
python server.py
```

El servidor estará disponible en `http://localhost:8000`

---

## CONFIGURACIÓN OAUTH

Para usar este servidor, necesitas configurar OAuth con un proveedor como Auth0 o Descope.

### Opción A: Auth0

1. Ve a [auth0.com](https://auth0.com) y crea una cuenta
2. Crea una nueva aplicación:
   - Dashboard → Applications → Create Application
   - Selecciona "Machine to Machine Applications"
3. Crea una API:
   - Dashboard → APIs → Create API
   - Name: `v0-proxy-api`
   - Identifier: `https://v0-proxy.example.com/api` (este será tu AUDIENCE)
4. Obtén tus valores:
   - **OAUTH_ISSUER**: `https://YOUR-DOMAIN.auth0.com/` (incluye la barra final)
   - **OAUTH_AUDIENCE**: El "Identifier" de tu API (ej: `https://v0-proxy.example.com/api`)

### Opción B: Descope

1. Ve a [descope.com](https://descope.com) y crea una cuenta
2. En el dashboard:
   - Settings → Project → Project ID (este será parte de tu ISSUER)
3. Crea una aplicación:
   - Applications → New Application
4. Obtén tus valores:
   - **OAUTH_ISSUER**: `https://api.descope.com/YOUR-PROJECT-ID`
   - **OAUTH_AUDIENCE**: El audience/identifier de tu aplicación

### Configurar en .env

Edita tu archivo `.env`:

```env
# API Key de v0.dev
V0_API_KEY=tu_api_key_de_v0

# Endpoint real de v0.dev (ACTUALIZA ESTO)
# Consulta la documentación oficial de v0.dev para el endpoint correcto
V0_ENDPOINT=https://api.v0.dev/generate

# OAuth desde tu proveedor
OAUTH_ISSUER=https://tu-dominio.auth0.com/
OAUTH_AUDIENCE=https://v0-proxy.example.com/api
```

### Obtener la API Key de v0.dev

1. Ve a [v0.dev](https://v0.dev)
2. Inicia sesión con tu cuenta
3. Ve a Settings o API Settings
4. Genera una nueva API Key
5. Copia la clave y pégala en `V0_API_KEY` en tu `.env`

**IMPORTANTE sobre V0_ENDPOINT:**
El endpoint en este código es un placeholder. Debes consultar la documentación oficial de v0.dev para obtener el endpoint real de su API. Busca en su documentación la sección de API o endpoints para obtener la URL correcta.

---

## Despliegue en Railway

### 1. Subir a GitHub

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/mcp-v0-proxy.git
git push -u origin main
```

### 2. Crear proyecto en Railway

1. Ve a [railway.app](https://railway.app)
2. Crea una cuenta o inicia sesión
3. Click en "New Project"
4. Selecciona "Deploy from GitHub repo"
5. Conecta tu repositorio `mcp-v0-proxy`

### 3. Configurar variables de entorno

En Railway dashboard:
1. Click en tu servicio
2. Ve a "Variables"
3. Añade estas variables:

```
V0_API_KEY=tu_api_key_real
V0_ENDPOINT=https://api.v0.dev/generate
OAUTH_ISSUER=https://tu-dominio.auth0.com/
OAUTH_AUDIENCE=https://v0-proxy.example.com/api
```

### 4. Obtener URL del servidor

1. En Railway, ve a "Settings"
2. En "Networking", genera un dominio público
3. Copia la URL (ejemplo: `https://mcp-v0-proxy-production.up.railway.app`)

---

## Añadir como Conector MCP Remoto en Claude

### En claude.ai (Web)

1. Ve a [claude.ai](https://claude.ai)
2. Click en "Settings" (esquina inferior izquierda)
3. Ve a "Connectors" o "MCP Servers"
4. Click en "Add custom connector" o "Add remote server"
5. Introduce los datos:
   - **Name**: `v0-proxy`
   - **URL**: `https://tu-servidor-railway.up.railway.app`
   - **Authentication**: OAuth
6. Click en "Connect" y completa el flujo de OAuth
7. Una vez autenticado, el conector estará listo

### En la App Móvil de Claude

1. Abre la app de Claude
2. Ve a Settings → Connectors
3. Tap en "Add remote server"
4. Introduce:
   - **Name**: `v0-proxy`
   - **Server URL**: `https://tu-servidor-railway.up.railway.app`
5. Tap en "Connect"
6. Completa el login OAuth en el navegador
7. Vuelve a la app

---

## Uso

Una vez conectado, puedes usar la tool desde Claude:

```
Genera un botón de React con estilos Tailwind
```

Claude llamará automáticamente a la tool `generate_ui` con tu prompt, y el servidor hará la petición a v0.dev retornando el código generado.

---

## Estructura del Proyecto

```
mcp-v0-proxy/
├── server.py          # Servidor MCP principal con OAuth
├── requirements.txt   # Dependencias Python
├── .env.example       # Plantilla de variables de entorno
└── README.md          # Esta documentación
```

---

## Solución de Problemas

### Error: "V0_API_KEY environment variable is required"

Asegúrate de haber creado el archivo `.env` con la API key correcta.

### Error: "v0.dev API error: 401"

Tu API key de v0.dev es inválida o ha expirado. Genera una nueva en v0.dev.

### Error: "Network error connecting to v0.dev"

Verifica que el endpoint `V0_ENDPOINT` sea correcto. Consulta la documentación de v0.dev.

### Error de OAuth: "Invalid issuer"

Verifica que `OAUTH_ISSUER` termine con `/` y sea la URL completa de tu proveedor OAuth.

### El servidor no inicia en Railway

1. Verifica los logs en Railway dashboard
2. Asegúrate de que todas las variables de entorno estén configuradas
3. Verifica que el puerto 8000 esté expuesto

---

## Seguridad

- Nunca subas tu archivo `.env` a GitHub (está en `.gitignore`)
- Rota tu API key de v0.dev regularmente
- Usa OAuth para autenticación, no expongas endpoints públicos
- Mantén las dependencias actualizadas

---

## Licencia

MIT

---

## Soporte

Para problemas con:
- **FastMCP**: [github.com/jlowin/fastmcp](https://github.com/jlowin/fastmcp)
- **v0.dev**: Consulta la documentación oficial de v0.dev
- **Railway**: [docs.railway.app](https://docs.railway.app)
