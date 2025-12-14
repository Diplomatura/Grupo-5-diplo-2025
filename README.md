# LuisitoIA 🤖⚖️

**Asistente Virtual Inteligente para Búsqueda y Recomendación de Libros Jurídicos**

Sistema completo de chat conversacional con arquitectura cliente-servidor, especializado en la librería jurídica de Alveroni Digital. Combina búsqueda semántica vectorial con inteligencia artificial generativa para ofrecer recomendaciones precisas y contextualizadas.

---

## 📋 Descripción General

**LuisitoIA** es una aplicación web moderna que permite a usuarios interactuar con un asistente virtual especializado en literatura jurídica. El sistema utiliza **RAG (Retrieval-Augmented Generation)** para combinar búsqueda vectorial en una base de datos de obras legales con la capacidad generativa de GPT-5-nano.

### ✨ Características Principales

- 💬 **Chat conversacional** con gestión de sesiones persistentes
- 🔍 **Búsqueda semántica** en base de datos vectorial Qdrant Cloud
- 🤖 **Agente inteligente** construido con LangGraph y LangChain
- 🎨 **Interfaz moderna** y responsiva con React 19 y TailwindCSS
- ⚡ **Arquitectura asíncrona** optimizada para alto rendimiento
- 🧠 **Memoria conversacional** con seguimiento de contexto por sesión
- 📚 **Agrupación inteligente** de resultados por obra jurídica

---

## 🏗️ Arquitectura del Sistema

```mermaid
graph TB
    subgraph "Frontend - React 19"
        UI[Interface de Usuario]
        Chat[Componente Chat]
        Session[Gestión de Sesiones]
    end
    
    subgraph "Backend - FastAPI"
        API[API REST /v1/chat]
        Agent[Agente LangGraph]
        Tools[Herramientas RAG]
    end
    
    subgraph "Servicios Externos"
        OpenAI[GPT-5-nano<br/>OpenAI]
        Qdrant[Qdrant Cloud<br/>Base Vectorial]
        Embed[text-embedding-3-small<br/>1536 dims]
    end
    
    UI --> Chat
    Chat --> Session
    Session -->|POST /v1/chat| API
    API --> Agent
    Agent --> Tools
    Tools -->|Embeddings| Embed
    Tools -->|Búsqueda Vectorial| Qdrant
    Agent -->|Generación| OpenAI
    API -->|Respuesta + thread_id| Session
```

### Flujo de Conversación

1. **Usuario** envía mensaje desde el frontend
2. **Frontend** incluye `thread_id` para mantener contexto
3. **Backend** recibe request y activa el agente LangGraph
4. **Agente** decide si necesita buscar información en Qdrant
5. **Tool RAG** genera embedding y busca obras relevantes
6. **Agente** genera respuesta contextualizada con GPT-5-nano
7. **Backend** retorna respuesta y `thread_id` actualizado
8. **Frontend** muestra respuesta y mantiene sesión

---

## 📁 Estructura del Proyecto

```
luisito_app/
├── backend/                    # API FastAPI + Agente LangGraph
│   ├── app/
│   │   ├── agent/             # Lógica del agente conversacional
│   │   │   ├── graph.py       # Definición del grafo LangGraph
│   │   │   ├── state.py       # Estado del agente
│   │   │   ├── tools.py       # Herramienta RAG para Qdrant
│   │   │   └── prompts/       # System prompts
│   │   ├── core/              # Configuración central
│   │   ├── models/            # Esquemas Pydantic
│   │   │   └── schemas.py     # ChatRequest, ChatResponse
│   │   ├── routers/           # Endpoints de la API
│   │   │   └── chat.py        # POST /v1/chat
│   │   ├── services/          # Servicios compartidos
│   │   │   └── providers.py   # Singletons (LLM, Qdrant, Embeddings)
│   │   └── main.py            # Aplicación FastAPI principal
│   ├── requirements.txt       # Dependencias Python
│   └── README.md              # Documentación del backend
│
├── frontend/                   # SPA React con Vite
│   ├── public/                # Assets estáticos
│   │   ├── alveroniDigital.png
│   │   └── luisitoIA.png
│   ├── src/
│   │   ├── App.jsx            # Componente principal de chat
│   │   ├── main.jsx           # Entry point
│   │   └── index.css          # Configuración Tailwind
│   ├── package.json           # Dependencias Node.js
│   ├── vite.config.js         # Configuración Vite
│   ├── tailwind.config.js     # Configuración TailwindCSS
│   └── README.md              # Documentación del frontend
│
├── .gitignore                 # Archivos ignorados por Git
└── README.md                  # Este archivo
```

---

## 🛠️ Stack Tecnológico

### Backend

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **Python** | 3.11+ | Lenguaje base |
| **FastAPI** | 0.124.0 | Framework web asíncrono |
| **LangChain** | 1.1.3 | Orquestación de LLM |
| **LangGraph** | 1.0.4 | Agentes con estado y memoria |
| **OpenAI** | ≥1.58.1 | GPT-5-nano + Embeddings |
| **Qdrant Client** | 1.16.1 | Base de datos vectorial |
| **Pydantic** | 2.12.5 | Validación de datos |
| **Uvicorn** | 0.38.0 | Servidor ASGI |

### Frontend

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **React** | 19.2.0 | Framework UI |
| **Vite** | 7.2.4 | Build tool y dev server |
| **TailwindCSS** | 3.4.18 | Framework CSS |
| **Lucide React** | 0.556.0 | Biblioteca de iconos |
| **ESLint** | 9.39.1 | Linting de código |

---

## 🚀 Instalación y Configuración

### Prerrequisitos

- **Python** ≥ 3.11
- **Node.js** ≥ 18.x
- **npm** ≥ 9.x
- **Cuenta OpenAI** con acceso a GPT-5-nano
- **Cuenta Qdrant Cloud** con colección configurada

### 1. Clonar el Repositorio

```bash
git clone <repository-url>
cd luisito_app
```

### 2. Configurar Backend

```bash
cd backend

# Crear entorno virtual
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env  # Edita .env con tus credenciales
```

**Variables de entorno requeridas (`.env`):**

```env
# OpenAI
OPENAI_API_KEY=sk-...

# Qdrant Cloud
QDRANT_URL=https://your-cluster.qdrant.io
QDRANT_API_KEY=your-api-key
QDRANT_COLLECTION=luisitodb

# Opcional
LOG_LEVEL=INFO
```

### 3. Configurar Frontend

```bash
cd ../frontend

# Instalar dependencias
npm install

# Configurar URL del backend (opcional)
# Edita src/App.jsx línea 7 si el backend no está en localhost:8000
```

### 4. Iniciar la Aplicación

**Terminal 1 - Backend:**

```bash
cd backend
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

El backend estará disponible en `http://localhost:8000`

**Terminal 2 - Frontend:**

```bash
cd frontend
npm run dev
```

El frontend estará disponible en `http://localhost:5173`

---

## 🔌 API Reference

### Endpoint de Chat

**URL:** `POST /v1/chat`

**Request Body:**

```json
{
  "message": "¿Qué libros recomiendas sobre derecho constitucional?",
  "thread_id": "uuid-string-or-null"
}
```

| Campo | Tipo | Requerido | Descripción |
|-------|------|-----------|-------------|
| `message` | string | ✅ | Mensaje del usuario |
| `thread_id` | string \| null | ❌ | ID de sesión (null para nueva sesión) |

**Response:**

```json
{
  "reply": "Te recomiendo las siguientes obras sobre derecho constitucional...",
  "thread_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `reply` | string | Respuesta del asistente |
| `thread_id` | string | ID de sesión (nuevo o existente) |

**Códigos de Estado:**

- `200` - Éxito
- `500` - Error interno del servidor

---

## 🧪 Testing

### Backend

```bash
cd backend
source .venv/bin/activate

# Verificar instalación
python -c "import langchain; import qdrant_client; print('OK')"

# Probar endpoint manualmente
curl -X POST http://localhost:8000/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hola", "thread_id": null}'
```

### Frontend

```bash
cd frontend

# Linting
npm run lint

# Build de producción
npm run build

# Previsualizar build
npm run preview
```

---

## 🎯 Características Técnicas Destacadas

### Backend

#### 1. **Agente LangGraph con Memoria**

El agente utiliza `MemorySaver` para mantener el historial conversacional basado en `thread_id`:

```python
# agent/graph.py
checkpointer = MemorySaver()
graph = workflow.compile(checkpointer=checkpointer)
```

#### 2. **Búsqueda Vectorial Agrupada**

La herramienta RAG agrupa resultados por obra jurídica para mejor contexto:

```python
# agent/tools.py
groups_result = await client.query_points_groups(
    collection_name=collection_name,
    query=models.NearestQuery(nearest=query_vector),
    group_by="id_doc",
    limit=3,      # 3 Obras
    group_size=10 # 10 Fragmentos por obra
)
```

#### 3. **Patrón Singleton para Servicios**

Optimización de recursos con `@lru_cache`:

```python
# services/providers.py
@lru_cache(maxsize=1)
def get_llm() -> BaseChatModel:
    return init_chat_model("gpt-5-nano", ...)
```

### Frontend

#### 1. **Gestión de Sesiones Persistentes**

```javascript
// App.jsx
const [currentThreadId, setCurrentThreadId] = useState(null);

// Se mantiene durante toda la conversación
const response = await fetch(`${API_BASE_URL}/v1/chat`, {
  method: 'POST',
  body: JSON.stringify({ message: input, thread_id: currentThreadId })
});
```

#### 2. **Scroll Automático Suave**

```javascript
useEffect(() => {
  messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
}, [messages]);
```

#### 3. **Diseño Responsivo Premium**

- Gradientes dinámicos
- Animaciones CSS personalizadas
- Componentes TailwindCSS optimizados

---

## 🐛 Troubleshooting

### ❌ Error: "OPENAI_API_KEY no encontrada"

**Solución:**
```bash
# Verificar que .env existe y contiene la clave
cat backend/.env | grep OPENAI_API_KEY

# Asegurarse de que dotenv se carga antes de importar módulos
# En main.py debe estar al inicio
```

### ❌ Error: "Error al conectar con el servidor"

**Causas posibles:**
1. Backend no está corriendo
2. CORS no configurado correctamente
3. URL del backend incorrecta en el frontend

**Solución:**
```bash
# Verificar que el backend responde
curl http://localhost:8000/v1/chat

# Revisar logs del backend
# Verificar configuración CORS en app/main.py
```

### ❌ Error: "Qdrant connection failed"

**Solución:**
```bash
# Verificar credenciales de Qdrant
echo $QDRANT_URL
echo $QDRANT_API_KEY

# Probar conexión manualmente
python -c "from qdrant_client import QdrantClient; client = QdrantClient(url='...', api_key='...'); print(client.get_collections())"
```

### ❌ Puerto 5173 ocupado

**Solución:**
```javascript
// vite.config.js
export default defineConfig({
  plugins: [react()],
  server: { port: 3000 }
})
```

---

## 🚀 Despliegue en Producción

### Backend (Railway / Render / Fly.io)

**Dockerfile sugerido:**

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Variables de entorno:**
- `OPENAI_API_KEY`
- `QDRANT_URL`
- `QDRANT_API_KEY`
- `QDRANT_COLLECTION`

### Frontend (Vercel / Netlify)

```bash
cd frontend
npm run build
# Desplegar carpeta dist/
```

**Configurar variable de entorno:**
```env
VITE_API_URL=https://your-backend.railway.app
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

---

## 📊 Métricas del Proyecto

- **Líneas de código (Backend):** ~400 líneas
- **Líneas de código (Frontend):** ~290 líneas
- **Componentes React:** 3
- **Endpoints API:** 1
- **Herramientas LangGraph:** 1 (retrieve_context)
- **Dependencias Python:** 15
- **Dependencias Node.js:** 15

---

## 🔐 Consideraciones de Seguridad

> [!CAUTION]
> **Recomendaciones críticas para producción:**

1. **Variables de entorno:** Nunca commitear `.env` al repositorio
2. **HTTPS:** Usar certificados SSL en producción
3. **Rate Limiting:** Implementar throttling para evitar abuso
4. **Validación de inputs:** Sanitizar mensajes del usuario
5. **CORS:** Configurar orígenes permitidos específicos
6. **Secrets Management:** Usar servicios como AWS Secrets Manager
7. **Logging:** No loguear información sensible (API keys, tokens)

---

## 📝 Documentación Adicional

- [Backend README](./backend/README.md) - Documentación técnica del backend
- [Frontend README](./frontend/README.md) - Documentación técnica del frontend
- [Frontend docs.md](./frontend/docs.md) - Documentación técnica detallada

---

## 🤝 Contribuciones

### Workflow de Desarrollo

1. Fork del repositorio
2. Crear rama feature: `git checkout -b feature/nueva-funcionalidad`
3. Desarrollar y probar cambios
4. Verificar linting: `npm run lint` (frontend) / `flake8` (backend)
5. Commit siguiendo [Conventional Commits](https://www.conventionalcommits.org/)
6. Push y crear Pull Request

### Estándares de Código

**Backend:**
- ✅ Type hints en todas las funciones
- ✅ Docstrings en funciones públicas
- ✅ Async/await para operaciones I/O
- ✅ Logging apropiado

**Frontend:**
- ✅ Componentes funcionales con Hooks
- ✅ Nombres descriptivos
- ✅ Seguir reglas de ESLint
- ✅ Comentarios en lógica compleja

---

## 📄 Licencia

Este proyecto es **privado** y pertenece a **Alveroni Digital**.

---

## 🆘 Soporte

Para problemas o preguntas:
1. Revisar sección de [Troubleshooting](#-troubleshooting)
2. Consultar documentación específica de backend/frontend
3. Abrir un issue en el repositorio

---

## 🙏 Agradecimientos

- **LangChain** por el framework de orquestación de LLMs
- **Qdrant** por la base de datos vectorial
- **OpenAI** por GPT-5-nano y embeddings
- **Vercel** por Vite y herramientas de desarrollo

---

**Desarrollado para Alveroni Digital**

*Última actualización: Diciembre 2025*
