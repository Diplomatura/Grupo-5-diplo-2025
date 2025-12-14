# LuisitoIA Frontend - Documentación

## 📋 Visión General

**LuisitoIA Frontend** es una aplicación web de chat interactiva construida con React y Vite. Proporciona una interfaz de usuario moderna y responsiva para interactuar con el asistente virtual LuisitoIA, diseñado específicamente para ayudar a los usuarios a buscar y encontrar libros.

### Características Principales

- 💬 **Interfaz de chat en tiempo real** con diseño moderno y animaciones fluidas
- 🎨 **Diseño responsivo** optimizado para dispositivos móviles y desktop
- 🔄 **Gestión de sesiones** con thread_id persistente para mantener el contexto de la conversación
- ⚡ **Rendimiento optimizado** utilizando Vite para desarrollo rápido y HMR (Hot Module Replacement)
- 🎯 **Experiencia de usuario premium** con TailwindCSS y componentes personalizados

---

## 🏗️ Arquitectura

### Stack Tecnológico

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **React** | 19.2.0 | Framework UI principal |
| **Vite** | 7.2.4 | Build tool y dev server |
| **TailwindCSS** | 3.4.18 | Framework CSS utility-first |
| **Lucide React** | 0.556.0 | Biblioteca de iconos |
| **ESLint** | 9.39.1 | Linting y calidad de código |

### Estructura del Proyecto

```
luisito_front/
├── public/                    # Archivos estáticos públicos
│   ├── alveroniDigital.png   # Logo de Alveroni Digital
│   ├── luisitoIA.png         # Avatar del asistente
│   └── vite.svg              # Favicon
├── src/                       # Código fuente
│   ├── assets/               # Assets del proyecto
│   ├── App.jsx               # Componente principal de la aplicación
│   ├── App.css               # Estilos del componente App
│   ├── main.jsx              # Punto de entrada de React
│   └── index.css             # Estilos globales y configuración Tailwind
├── index.html                # HTML base
├── package.json              # Dependencias y scripts
├── vite.config.js            # Configuración de Vite
├── tailwind.config.js        # Configuración de TailwindCSS
├── postcss.config.js         # Configuración de PostCSS
├── eslint.config.js          # Configuración de ESLint
└── .gitignore                # Archivos ignorados por Git
```

### Componentes Principales

#### 1. **ChatInterface** ([App.jsx](file:///home/ltorres/luisito_front/src/App.jsx))
Componente principal que gestiona toda la lógica del chat:
- **Estado de mensajes**: Mantiene el historial de la conversación
- **Gestión de thread_id**: Persiste el ID de sesión entre mensajes
- **Comunicación con API**: Realiza peticiones POST a `/v1/chat`
- **Auto-scroll**: Desplazamiento automático al último mensaje

#### 2. **Header** ([App.jsx](file:///home/ltorres/luisito_front/src/App.jsx#L13-L40))
Barra superior con:
- Logo de Alveroni Digital
- Botón de reinicio de sesión

#### 3. **ChatMessage** ([App.jsx](file:///home/ltorres/luisito_front/src/App.jsx#L42-L78))
Renderiza mensajes individuales con:
- Avatar diferenciado (usuario vs. asistente)
- Burbujas de chat con estilos personalizados
- Animaciones de entrada

### Flujo de Datos

```mermaid
sequenceDiagram
    participant User
    participant ChatInterface
    participant API
    participant Backend

    User->>ChatInterface: Escribe mensaje
    ChatInterface->>ChatInterface: Actualiza estado local
    ChatInterface->>API: POST /v1/chat {message, thread_id}
    API->>Backend: Procesa solicitud
    Backend-->>API: {reply, thread_id}
    API-->>ChatInterface: Respuesta JSON
    ChatInterface->>ChatInterface: Actualiza mensajes y thread_id
    ChatInterface->>User: Muestra respuesta del asistente
```

---

## ⚙️ Configuración

### Variables de Entorno

La aplicación utiliza una configuración base definida en [App.jsx](file:///home/ltorres/luisito_front/src/App.jsx#L7):

```javascript
const API_BASE_URL = 'http://localhost:8000';
```

> [!IMPORTANT]
> Para producción, deberás modificar esta URL para apuntar a tu servidor backend desplegado.

### Configuración de Vite

El archivo [vite.config.js](file:///home/ltorres/luisito_front/vite.config.js) contiene la configuración mínima:

```javascript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
})
```

### Configuración de TailwindCSS

[tailwind.config.js](file:///home/ltorres/luisito_front/tailwind.config.js) define los archivos a procesar:

```javascript
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

---

## 🚀 Pasos de Instalación y Ejecución

### Prerrequisitos

- **Node.js** >= 18.x
- **npm** >= 9.x (incluido con Node.js)

### 1. Clonar el Repositorio

```bash
git clone <url-del-repositorio>
cd luisito_front
```

### 2. Instalar Dependencias

```bash
npm install
```

Este comando instalará todas las dependencias listadas en [package.json](file:///home/ltorres/luisito_front/package.json):

**Dependencias de producción:**
- `react` y `react-dom`: Framework UI
- `lucide-react`: Iconos

**Dependencias de desarrollo:**
- `vite`: Build tool
- `@vitejs/plugin-react`: Plugin de React para Vite
- `tailwindcss`, `autoprefixer`, `postcss`: Procesamiento CSS
- `eslint` y plugins: Linting

### 3. Iniciar Servidor de Desarrollo

```bash
npm run dev
```

Este comando:
- Inicia el servidor de desarrollo de Vite
- Habilita Hot Module Replacement (HMR)
- Por defecto, la aplicación estará disponible en `http://localhost:5173`

> [!TIP]
> Vite mostrará la URL exacta en la consola. Si el puerto 5173 está ocupado, usará el siguiente disponible.

### 4. Verificar Conexión con Backend

Asegúrate de que el backend esté corriendo en `http://localhost:8000` antes de usar la aplicación. El frontend espera que el endpoint `/v1/chat` esté disponible.

### 5. Build para Producción

```bash
npm run build
```

Este comando:
- Genera una versión optimizada en la carpeta `dist/`
- Minifica y optimiza todos los assets
- Prepara la aplicación para despliegue

### 6. Preview de Build de Producción

```bash
npm run preview
```

Sirve la versión de producción localmente para verificar antes de desplegar.

---

## 🔌 Integración con Backend

### Endpoint de Chat

**URL:** `POST http://localhost:8000/v1/chat`

**Request Body:**
```json
{
  "message": "¿Qué libro me recomiendas?",
  "thread_id": "uuid-string-or-null"
}
```

**Response:**
```json
{
  "reply": "Te recomiendo...",
  "thread_id": "uuid-string"
}
```

### Gestión de Sesiones

El componente `ChatInterface` mantiene el `thread_id` en el estado local:

```javascript
const [currentThreadId, setCurrentThreadId] = useState(null);
```

- **Primera interacción**: Se envía `thread_id: null`
- **Respuesta del backend**: Retorna un `thread_id` único
- **Siguientes mensajes**: Se envía el mismo `thread_id` para mantener contexto
- **Reinicio de sesión**: Se resetea a `null` al hacer clic en "Nueva Sesión"

---

## 🎨 Personalización

### Colores del Tema

El color principal es **#D32F2F** (rojo). Para cambiarlo, busca y reemplaza en [App.jsx](file:///home/ltorres/luisito_front/src/App.jsx):

```javascript
// Ejemplos de uso actual:
className="bg-[#D32F2F] text-white"
className="hover:text-[#D32F2F]"
className="focus-within:ring-[#D32F2F]/20"
```

### Imágenes y Branding

Reemplaza los archivos en la carpeta `public/`:
- `alveroniDigital.png`: Logo del header
- `luisitoIA.png`: Avatar del asistente
- `vite.svg`: Favicon

### Mensaje de Bienvenida

Modifica el mensaje inicial en [App.jsx](file:///home/ltorres/luisito_front/src/App.jsx#L81-L86):

```javascript
const [messages, setMessages] = useState([
  {
    role: 'assistant',
    content: '¡Hola! Soy LuisitoIA. ¿Que libro estás buscando?'
  }
]);
```

---

## 🧪 Scripts Disponibles

| Comando | Descripción |
|---------|-------------|
| `npm run dev` | Inicia servidor de desarrollo con HMR |
| `npm run build` | Genera build de producción en `dist/` |
| `npm run preview` | Previsualiza build de producción |
| `npm run lint` | Ejecuta ESLint para verificar calidad de código |

---

## 📦 Dependencias Clave

### Producción

```json
{
  "lucide-react": "^0.556.0",  // Iconos: Send, User, Bot, Menu, LogOut, Trash2
  "react": "^19.2.0",           // Framework UI
  "react-dom": "^19.2.0"        // Renderizado DOM
}
```

### Desarrollo

```json
{
  "@vitejs/plugin-react": "^5.1.1",  // Soporte React en Vite
  "tailwindcss": "^3.4.18",          // Framework CSS
  "vite": "^7.2.4",                  // Build tool
  "eslint": "^9.39.1"                // Linting
}
```

---

## 🐛 Troubleshooting

### Error de Conexión con Backend

**Síntoma:** "Lo siento, hubo un error al conectar con el servidor."

**Solución:**
1. Verifica que el backend esté corriendo en `http://localhost:8000`
2. Comprueba que el endpoint `/v1/chat` esté disponible
3. Revisa la consola del navegador para más detalles del error

### Puerto 5173 Ocupado

**Síntoma:** Vite no puede iniciar en el puerto por defecto

**Solución:**
- Vite automáticamente usará el siguiente puerto disponible
- O especifica un puerto manualmente en [vite.config.js](file:///home/ltorres/luisito_front/vite.config.js):

```javascript
export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000
  }
})
```

### Estilos de TailwindCSS No Aplican

**Síntoma:** Las clases de Tailwind no se renderizan

**Solución:**
1. Verifica que [index.css](file:///home/ltorres/luisito_front/src/index.css) contenga las directivas de Tailwind
2. Asegúrate de que el archivo esté importado en [main.jsx](file:///home/ltorres/luisito_front/src/main.jsx)
3. Reinicia el servidor de desarrollo

---

## 📝 Notas Adicionales

- El proyecto usa **React 19** con StrictMode habilitado
- Las animaciones están implementadas con CSS puro y clases de Tailwind
- El auto-scroll usa `scrollIntoView` con comportamiento suave
- Los mensajes se renderizan con un índice como key (considera usar IDs únicos en producción)

---

## 🤝 Contribuciones

Para contribuir al proyecto:

1. Asegúrate de que el código pase el linter: `npm run lint`
2. Prueba los cambios en desarrollo: `npm run dev`
3. Verifica el build de producción: `npm run build && npm run preview`

---

## 📄 Licencia

Este proyecto es privado según lo especificado en [package.json](file:///home/ltorres/luisito_front/package.json).
