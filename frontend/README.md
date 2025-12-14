# LuisitoIA Frontend 🤖💬

Interfaz de usuario moderna y responsiva para el asistente virtual **LuisitoIA**, especializado en búsqueda y recomendación de libros.

---

## 📋 Descripción General

**LuisitoIA Frontend** es una aplicación web de chat interactiva construida con **React 19** y **Vite**, que proporciona una experiencia de usuario premium para interactuar con el asistente virtual LuisitoIA. La aplicación está optimizada para ofrecer conversaciones fluidas con gestión de sesiones persistentes y una interfaz moderna diseñada con TailwindCSS.

### ✨ Características Principales

- 💬 **Chat en tiempo real** con interfaz moderna y animaciones fluidas
- 🎨 **Diseño responsivo** optimizado para móviles, tablets y desktop
- 🔄 **Gestión de sesiones** con `thread_id` persistente para mantener contexto conversacional
- ⚡ **Hot Module Replacement (HMR)** para desarrollo rápido con Vite
- 🎯 **UX Premium** con TailwindCSS y componentes personalizados
- 🖼️ **Avatares personalizados** para usuario y asistente
- 🔔 **Indicadores visuales** de estado de escritura y carga
- 🗑️ **Reinicio de sesión** para comenzar conversaciones nuevas

---

## 🛠️ Stack Tecnológico

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **React** | 19.2.0 | Framework UI principal con StrictMode |
| **Vite** | 7.2.4 | Build tool y servidor de desarrollo |
| **TailwindCSS** | 3.4.18 | Framework CSS utility-first |
| **Lucide React** | 0.556.0 | Biblioteca de iconos moderna |
| **ESLint** | 9.39.1 | Linting y calidad de código |
| **PostCSS** | 8.5.6 | Procesamiento CSS con Autoprefixer |

---

## 📁 Estructura del Proyecto

```
frontend/
├── public/                    # Archivos estáticos públicos
│   ├── alveroniDigital.png   # Logo corporativo (header)
│   ├── luisitoIA.png         # Avatar del asistente (8.8MB)
│   └── vite.svg              # Favicon por defecto
│
├── src/                       # Código fuente
│   ├── assets/               # Assets del proyecto
│   │   └── react.svg         # Logo de React
│   ├── App.jsx               # Componente principal (238 líneas)
│   ├── App.css               # Estilos legacy (no utilizados activamente)
│   ├── main.jsx              # Punto de entrada de React
│   └── index.css             # Configuración de Tailwind
│
├── index.html                # HTML base de la SPA
├── package.json              # Dependencias y scripts npm
├── vite.config.js            # Configuración de Vite
├── tailwind.config.js        # Configuración de TailwindCSS
├── postcss.config.js         # Configuración de PostCSS
├── eslint.config.js          # Configuración de ESLint
├── docs.md                   # Documentación técnica detallada
└── README.md                 # Este archivo
```

---

## 🏗️ Arquitectura de Componentes

### Componente Principal: `ChatInterface`

Ubicado en [App.jsx](./src/App.jsx), este componente gestiona toda la lógica de la aplicación:

**Estados principales:**
- `messages`: Array de objetos `{role, content}` con el historial del chat
- `input`: Texto actual del input del usuario
- `isTyping`: Indicador de estado de carga
- `currentThreadId`: ID de sesión persistente para mantener contexto

**Funcionalidades:**
- ✅ Renderizado de mensajes con scroll automático
- ✅ Envío de mensajes al backend via POST `/v1/chat`
- ✅ Gestión de `thread_id` para continuidad conversacional
- ✅ Manejo de errores de conexión
- ✅ Reinicio de sesión

### Subcomponentes

#### 1. **Header** ([App.jsx#L13-L40](./src/App.jsx))
```jsx
<Header onResetSession={handleReset} />
```
- Logo de Alveroni Digital
- Botón "Nueva Sesión" con icono de papelera
- Sticky positioning en la parte superior

#### 2. **ChatMessage** ([App.jsx#L42-L78](./src/App.jsx))
```jsx
<ChatMessage msg={{role: 'user'|'assistant', content: string}} />
```
- Avatar diferenciado (User icon vs. LuisitoIA image)
- Burbujas de chat con estilos personalizados
- Alineación condicional (derecha para usuario, izquierda para asistente)
- Animación de entrada `fadeIn`

---

## 🔌 Integración con Backend

### Endpoint de Chat

**URL:** `POST http://localhost:8000/v1/chat`

**Request:**
```json
{
  "message": "¿Qué libro me recomiendas sobre inteligencia artificial?",
  "thread_id": "uuid-string-or-null"
}
```

**Response:**
```json
{
  "reply": "Te recomiendo 'Superintelligence' de Nick Bostrom...",
  "thread_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

### Flujo de Gestión de Sesiones

```mermaid
sequenceDiagram
    participant U as Usuario
    participant F as Frontend
    participant B as Backend

    U->>F: Escribe primer mensaje
    F->>B: POST /v1/chat {message, thread_id: null}
    B->>B: Crea nueva sesión
    B-->>F: {reply, thread_id: "uuid-1234"}
    F->>F: Guarda thread_id en estado
    
    U->>F: Escribe segundo mensaje
    F->>B: POST /v1/chat {message, thread_id: "uuid-1234"}
    B->>B: Recupera contexto de sesión
    B-->>F: {reply, thread_id: "uuid-1234"}
    
    U->>F: Click en "Nueva Sesión"
    F->>F: Reset thread_id a null
```

---

## 🚀 Instalación y Configuración

### Prerrequisitos

- **Node.js** >= 18.x
- **npm** >= 9.x (incluido con Node.js)
- **Backend** corriendo en `http://localhost:8000`

### 1. Instalar Dependencias

```bash
cd frontend
npm install
```

Esto instalará:
- **Producción:** `react`, `react-dom`, `lucide-react`
- **Desarrollo:** `vite`, `@vitejs/plugin-react`, `tailwindcss`, `autoprefixer`, `postcss`, `eslint` + plugins

### 2. Configurar URL del Backend (Opcional)

Por defecto, la aplicación se conecta a `http://localhost:8000`. Para cambiar esto, edita [src/App.jsx](./src/App.jsx):

```javascript
// Línea 7
const API_BASE_URL = 'http://localhost:8000'; // Cambia esto para producción
```

> [!IMPORTANT]
> En producción, considera usar variables de entorno con `import.meta.env.VITE_API_URL`

### 3. Iniciar Servidor de Desarrollo

```bash
npm run dev
```

La aplicación estará disponible en `http://localhost:5173` (o el siguiente puerto disponible).

**Características del servidor de desarrollo:**
- ⚡ Hot Module Replacement (HMR)
- 🔄 Recarga automática al guardar cambios
- 🐛 Source maps para debugging

### 4. Build para Producción

```bash
npm run build
```

Genera una versión optimizada en `dist/`:
- Minificación de JS y CSS
- Tree-shaking de código no utilizado
- Optimización de assets
- Hashing de archivos para cache busting

### 5. Previsualizar Build de Producción

```bash
npm run preview
```

Sirve la carpeta `dist/` localmente para verificar antes de desplegar.

---

## 📜 Scripts Disponibles

| Comando | Descripción |
|---------|-------------|
| `npm run dev` | Inicia servidor de desarrollo con HMR en puerto 5173 |
| `npm run build` | Genera build optimizado en `dist/` |
| `npm run preview` | Previsualiza build de producción localmente |
| `npm run lint` | Ejecuta ESLint para verificar calidad de código |

---

## ⚙️ Configuración Detallada

### Vite ([vite.config.js](./vite.config.js))

```javascript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()], // Soporte para JSX y Fast Refresh
})
```

**Posibles extensiones:**
```javascript
export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,              // Puerto personalizado
    proxy: {                 // Proxy para evitar CORS en desarrollo
      '/api': 'http://localhost:8000'
    }
  },
  build: {
    outDir: 'dist',
    sourcemap: true          // Generar source maps en producción
  }
})
```

### TailwindCSS ([tailwind.config.js](./tailwind.config.js))

```javascript
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}", // Archivos a procesar
  ],
  theme: {
    extend: {}, // Personalización de tema
  },
  plugins: [],
}
```

### ESLint ([eslint.config.js](./eslint.config.js))

Configuración moderna con flat config:
- ✅ Reglas recomendadas de JavaScript
- ✅ Plugin de React Hooks
- ✅ Plugin de React Refresh
- ✅ Ignora carpeta `dist/`
- ✅ Permite variables no usadas en mayúsculas (constantes)

---

## 🎨 Personalización

### Cambiar Colores del Tema

El color principal es **#D32F2F** (Material Red 700). Para cambiarlo:

1. Busca todas las ocurrencias en [src/App.jsx](./src/App.jsx):
   ```javascript
   bg-[#D32F2F]           // Fondo de burbujas de usuario
   text-[#D32F2F]         // Color de texto del asistente
   hover:bg-[#b71c1c]     // Hover del botón de envío
   ring-[#D32F2F]/20      // Ring de focus del input
   ```

2. Reemplaza con tu color preferido:
   ```javascript
   bg-[#1976D2]           // Ejemplo: Material Blue 700
   ```

### Cambiar Imágenes y Branding

Reemplaza los archivos en `public/`:

| Archivo | Uso | Dimensiones Recomendadas |
|---------|-----|--------------------------|
| `alveroniDigital.png` | Logo del header | 200x50px (aprox.) |
| `luisitoIA.png` | Avatar del asistente | 512x512px (cuadrado) |
| `vite.svg` | Favicon | 32x32px |

> [!TIP]
> Optimiza `luisitoIA.png` (actualmente 8.8MB) con herramientas como TinyPNG o ImageOptim

### Modificar Mensaje de Bienvenida

Edita el estado inicial en [src/App.jsx](./src/App.jsx) (línea 81-86):

```javascript
const [messages, setMessages] = useState([
  {
    role: 'assistant',
    content: '¡Hola! Soy LuisitoIA. ¿Qué libro estás buscando?' // Cambia esto
  }
]);
```

### Añadir Variables de Entorno

1. Crea `.env` en la raíz del proyecto:
   ```env
   VITE_API_URL=http://localhost:8000
   VITE_APP_NAME=LuisitoIA
   ```

2. Úsalas en el código:
   ```javascript
   const API_BASE_URL = import.meta.env.VITE_API_URL;
   ```

> [!WARNING]
> Solo las variables con prefijo `VITE_` son expuestas al cliente

---

## 🧪 Testing y Calidad de Código

### Linting

```bash
npm run lint
```

Verifica:
- ✅ Sintaxis de JavaScript/JSX
- ✅ Reglas de React Hooks
- ✅ Variables no utilizadas
- ✅ Mejores prácticas de React

### Recomendaciones para Testing (No implementado)

Para añadir tests, considera:

```bash
npm install -D vitest @testing-library/react @testing-library/jest-dom
```

Ejemplo de test para `ChatMessage`:
```javascript
import { render, screen } from '@testing-library/react'
import { ChatMessage } from './App'

test('renders user message correctly', () => {
  render(<ChatMessage msg={{role: 'user', content: 'Hello'}} />)
  expect(screen.getByText('Hello')).toBeInTheDocument()
  expect(screen.getByText('Tú')).toBeInTheDocument()
})
```

---

## 🐛 Troubleshooting

### ❌ Error: "Lo siento, hubo un error al conectar con el servidor"

**Causas posibles:**
1. Backend no está corriendo
2. URL del backend incorrecta
3. CORS no configurado en el backend
4. Endpoint `/v1/chat` no disponible

**Soluciones:**
```bash
# Verificar que el backend esté corriendo
curl http://localhost:8000/v1/chat

# Revisar logs del navegador (F12 > Console)
# Verificar logs del backend
```

### ❌ Puerto 5173 Ocupado

Vite automáticamente usará el siguiente puerto disponible. Para forzar un puerto específico:

```javascript
// vite.config.js
export default defineConfig({
  plugins: [react()],
  server: { port: 3000 }
})
```

### ❌ Estilos de TailwindCSS No Aplican

**Verificar:**
1. `index.css` contiene las directivas de Tailwind:
   ```css
   @tailwind base;
   @tailwind components;
   @tailwind utilities;
   ```
2. `index.css` está importado en `main.jsx`
3. Reiniciar el servidor de desarrollo

### ❌ Imágenes No Se Cargan

**Verificar:**
1. Las imágenes están en `public/` (no en `src/`)
2. Las rutas comienzan con `/` (ej: `/luisitoIA.png`)
3. Los nombres de archivo coinciden exactamente (case-sensitive en Linux)

---

## 📦 Dependencias Detalladas

### Producción

```json
{
  "lucide-react": "^0.556.0",  // Iconos: Send, User, Bot, Trash2
  "react": "^19.2.0",           // Framework UI con nuevas características
  "react-dom": "^19.2.0"        // Renderizado DOM
}
```

### Desarrollo

```json
{
  "@eslint/js": "^9.39.1",
  "@types/react": "^19.2.5",              // Type definitions
  "@types/react-dom": "^19.2.3",
  "@vitejs/plugin-react": "^5.1.1",       // Soporte React en Vite
  "autoprefixer": "^10.4.22",             // Prefijos CSS automáticos
  "eslint": "^9.39.1",
  "eslint-plugin-react-hooks": "^7.0.1",  // Reglas de Hooks
  "eslint-plugin-react-refresh": "^0.4.24",
  "globals": "^16.5.0",
  "postcss": "^8.5.6",
  "tailwindcss": "^3.4.18",
  "vite": "^7.2.4"
}
```

---

## 🚀 Despliegue

### Opción 1: Vercel (Recomendado)

```bash
npm install -g vercel
vercel
```

Configuración automática detectada. Asegúrate de configurar la variable de entorno `VITE_API_URL` en el dashboard de Vercel.

### Opción 2: Netlify

```bash
npm run build
# Sube la carpeta dist/ a Netlify
```

**netlify.toml:**
```toml
[build]
  command = "npm run build"
  publish = "dist"

[[redirects]]
  from = "/*"
  to = "/index.html"
  status = 200
```

### Opción 3: Servidor Estático (Nginx)

```nginx
server {
    listen 80;
    server_name luisitoai.example.com;
    root /var/www/luisitoai/dist;
    
    location / {
        try_files $uri $uri/ /index.html;
    }
}
```

---

## 📊 Métricas del Proyecto

- **Líneas de código:** ~290 (sin contar dependencias)
- **Componentes React:** 3 (ChatInterface, Header, ChatMessage)
- **Tamaño del bundle (estimado):** ~150KB (gzipped)
- **Tiempo de build:** ~5-10 segundos
- **Dependencias de producción:** 3
- **Dependencias de desarrollo:** 12

---

## 🔐 Consideraciones de Seguridad

> [!CAUTION]
> **Recomendaciones para producción:**

1. **Sanitización de inputs:** Considera usar DOMPurify si el backend retorna HTML
2. **HTTPS:** Siempre usa HTTPS en producción
3. **Variables de entorno:** No expongas API keys en el código
4. **CSP Headers:** Configura Content Security Policy en el servidor
5. **Rate limiting:** Implementa throttling en el frontend para evitar spam

---

## 📝 Notas Técnicas

- **React 19:** Usa las últimas características incluyendo mejoras en Concurrent Rendering
- **StrictMode:** Habilitado para detectar problemas potenciales
- **Keys en listas:** Actualmente usa índices (considera IDs únicos en producción)
- **Scroll automático:** Implementado con `scrollIntoView({behavior: 'smooth'})`
- **Animaciones:** CSS puro con `@keyframes` y clases de Tailwind
- **Gestión de estado:** useState (considera Context API o Zustand para escalar)

---

## 🤝 Contribuciones

### Workflow de Desarrollo

1. **Fork y clone** del repositorio
2. **Instala dependencias:** `npm install`
3. **Crea una rama:** `git checkout -b feature/nueva-funcionalidad`
4. **Desarrolla y prueba:** `npm run dev`
5. **Verifica linting:** `npm run lint`
6. **Build de producción:** `npm run build && npm run preview`
7. **Commit y push:** Sigue [Conventional Commits](https://www.conventionalcommits.org/)
8. **Abre un Pull Request**

### Estándares de Código

- ✅ Usa componentes funcionales con Hooks
- ✅ Mantén componentes pequeños y reutilizables
- ✅ Sigue las reglas de ESLint
- ✅ Documenta funciones complejas
- ✅ Usa nombres descriptivos para variables y funciones

---

## 📄 Licencia

Este proyecto es **privado** según lo especificado en [package.json](./package.json).

---

## 📚 Recursos Adicionales

- [Documentación de React 19](https://react.dev/)
- [Guía de Vite](https://vite.dev/)
- [TailwindCSS Docs](https://tailwindcss.com/)
- [Lucide Icons](https://lucide.dev/)
- [Documentación técnica detallada](./docs.md)

---

## 🆘 Soporte

Para problemas o preguntas:
1. Revisa la sección de [Troubleshooting](#-troubleshooting)
2. Consulta [docs.md](./docs.md) para documentación técnica detallada
3. Abre un issue en el repositorio del proyecto

---

**Desarrollado con ❤️ para Alveroni Digital**
