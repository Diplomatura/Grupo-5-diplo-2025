# Backend - LuisitoIA 🤖⚖️

**API REST con Agente Conversacional para Búsqueda Jurídica**

Sistema backend basado en FastAPI que implementa un agente inteligente con LangGraph para búsqueda y recomendación de obras jurídicas mediante RAG (Retrieval-Augmented Generation).

---

## 📋 Descripción

Este backend proporciona una API REST que expone un agente conversacional especializado en literatura jurídica. Utiliza:

- **LangGraph** para orquestación de agentes con estado y memoria
- **Qdrant Cloud** para búsqueda semántica vectorial
- **GPT-5-nano** para generación de respuestas contextualizadas
- **FastAPI** para una API asíncrona de alto rendimiento

### ✨ Características Principales

- 🔄 **Agente con estado** usando LangGraph y MemorySaver
- 🧠 **Memoria conversacional** persistente por sesión (thread_id)
- 🔍 **Búsqueda vectorial agrupada** por obra jurídica
- ⚡ **Arquitectura asíncrona** end-to-end
- 🛠️ **Patrón Singleton** para servicios compartidos
- 📊 **Logging estructurado** para debugging

---

## 🏗️ Arquitectura

```mermaid
graph TB
    subgraph "API Layer"
        Router["/v1/chat<br/>FastAPI Router"]
    end
    
    subgraph "Agent Layer - LangGraph"
        Graph[Agent Graph]
        AgentNode[Agent Node]
        ToolsNode[Tools Node]
        Memory[MemorySaver<br/>Checkpointer]
    end
    
    subgraph "Tools"
        RAG[retrieve_context<br/>Tool]
    end
    
    subgraph "Services - Singletons"
        LLM[GPT-5-nano]
        Embeddings[text-embedding-3-small]
        Qdrant[AsyncQdrantClient]
    end
    
    Router --> Graph
    Graph --> AgentNode
    AgentNode --> ToolsNode
    ToolsNode --> RAG
    RAG --> Embeddings
    RAG --> Qdrant
    AgentNode --> LLM
    Graph --> Memory
```

### Flujo de Ejecución

1. **Request** → Endpoint `/v1/chat` recibe `{message, thread_id}`
2. **Thread Management** → Genera o reutiliza `thread_id` para la sesión
3. **Agent Invocation** → LangGraph ejecuta el grafo con el estado conversacional
4. **Tool Calling** → El agente decide si necesita llamar a `retrieve_context`
5. **RAG Search** → Genera embedding y busca en Qdrant (agrupado por obra)
6. **Response Generation** → GPT-5-nano genera respuesta contextualizada
7. **Response** → Retorna `{reply, thread_id}` al cliente

---

## 📁 Estructura del Proyecto

```
backend/
├── app/
│   ├── agent/                  # Lógica del agente LangGraph
│   │   ├── graph.py            # Definición del grafo y nodos
│   │   ├── state.py            # Esquema del estado (AgentState)
│   │   ├── tools.py            # Herramienta RAG (retrieve_context)
│   │   └── prompts/            # System prompts
│   │       └── SYSTEM_PROMPT_TEXT.md
│   │
│   ├── core/                   # Configuración central
│   │   └── config.py           # Variables de entorno
│   │
│   ├── models/                 # Esquemas Pydantic
│   │   └── schemas.py          # ChatRequest, ChatResponse
│   │
│   ├── routers/                # Endpoints de la API
│   │   └── chat.py             # POST /v1/chat
│   │
│   ├── services/               # Servicios compartidos (Singletons)
│   │   └── providers.py        # get_llm, get_qdrant_client, get_embeddings
│   │
│   └── main.py                 # Aplicación FastAPI principal
│
├── .env                        # Variables de entorno (NO commitear)
├── requirements.txt            # Dependencias Python
└── README.md                   # Este archivo
```

---

## 🛠️ Stack Tecnológico

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **Python** | 3.11+ | Lenguaje base |
| **FastAPI** | 0.124.0 | Framework web asíncrono |
| **Uvicorn** | 0.38.0 | Servidor ASGI |
| **LangChain** | 1.1.3 | Orquestación de LLM |
| **LangChain Core** | 1.1.3 | Abstracciones base |
| **LangChain OpenAI** | 1.1.1 | Integración OpenAI |
| **LangGraph** | 1.0.4 | Agentes con estado y memoria |
| **OpenAI** | ≥1.58.1 | GPT-5-nano + Embeddings |
| **Qdrant Client** | 1.16.1 | Base de datos vectorial |
| **Pydantic** | 2.12.5 | Validación de datos |
| **Pydantic Settings** | 2.7.1 | Gestión de configuración |
| **Python Dotenv** | 1.2.1 | Carga de variables de entorno |

---

## 🚀 Instalación

### Prerrequisitos

- **Python** ≥ 3.11
- **pip** actualizado
- **Cuenta OpenAI** con acceso a GPT-5-nano
- **Cuenta Qdrant Cloud** con colección configurada

### 1. Crear Entorno Virtual

```bash
cd backend

# Crear entorno virtual
python -m venv .venv

# Activar entorno virtual
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows
```

### 2. Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar Variables de Entorno

Crea un archivo `.env` en el directorio `backend/`:

```env
# OpenAI
OPENAI_API_KEY=sk-proj-...

# Qdrant Cloud
QDRANT_URL=https://your-cluster.qdrant.io
QDRANT_API_KEY=your-api-key-here
QDRANT_COLLECTION=luisitodb

# Opcional
LOG_LEVEL=INFO
```

> [!CAUTION]
> **Nunca commitear el archivo `.env` al repositorio.** Asegúrate de que esté incluido en `.gitignore`.

### 4. Verificar Instalación

```bash
# Verificar que las dependencias se instalaron correctamente
python -c "import langchain; import qdrant_client; import fastapi; print('✅ Instalación exitosa')"
```

---

## ▶️ Ejecución

### Modo Desarrollo

```bash
cd backend
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

El servidor estará disponible en:
- **API:** `http://localhost:8000`
- **Documentación interactiva:** `http://localhost:8000/docs`

### Modo Producción

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

---

## 🔌 API Reference

### Endpoint de Chat

**URL:** `POST /v1/chat`

**Headers:**
```
Content-Type: application/json
```

**Request Body:**

```json
{
  "message": "¿Qué libros recomiendas sobre derecho constitucional?",
  "thread_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

| Campo | Tipo | Requerido | Descripción |
|-------|------|-----------|-------------|
| `message` | string | ✅ | Mensaje del usuario |
| `thread_id` | string \| null | ❌ | ID de sesión (null para nueva sesión) |

**Response:**

```json
{
  "reply": "Te recomiendo las siguientes obras sobre derecho constitucional:\n\n--- OBRA: Derecho Constitucional Argentino (ID: 12345) ---\nAutores: Juan Pérez\nFRAGMENTOS:\n> El derecho constitucional es...",
  "thread_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `reply` | string | Respuesta generada por el agente |
| `thread_id` | string | ID de sesión (nuevo o existente) |

**Códigos de Estado:**

- `200 OK` - Éxito
- `500 Internal Server Error` - Error en el agente o servicios externos

**Ejemplo con cURL:**

```bash
curl -X POST http://localhost:8000/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Hola, ¿qué libros tienes sobre derecho penal?",
    "thread_id": null
  }'
```

---

## 🧩 Componentes Principales

### 1. Agent Graph (`app/agent/graph.py`)

Define el grafo de ejecución del agente usando LangGraph:

```python
# Estructura del grafo
START → agent_node → [tools_condition] → tools_node → agent_node → END
                                      ↓
                                     END
```

**Características:**
- **MemorySaver:** Mantiene historial conversacional en RAM basado en `thread_id`
- **Nodos asíncronos:** Optimizados para FastAPI
- **System Prompt:** Cargado desde archivo markdown
- **Tool Binding:** LLM vinculado con herramienta `retrieve_context`

### 2. RAG Tool (`app/agent/tools.py`)

Herramienta `retrieve_context` para búsqueda semántica:

**Estrategia de búsqueda:**
1. **Búsqueda agrupada** (preferida):
   - Agrupa resultados por `id_doc` (obra jurídica)
   - Retorna 3 obras con 10 fragmentos cada una
   - Mejor contexto para obras extensas

2. **Fallback plano** (si falla agrupación):
   - Búsqueda vectorial simple
   - Retorna 3 fragmentos individuales

**Parámetros de búsqueda:**
```python
query_points_groups(
    collection_name="luisitodb",
    query=models.NearestQuery(nearest=query_vector),
    group_by="id_doc",
    limit=3,        # 3 obras
    group_size=10   # 10 fragmentos por obra
)
```

### 3. Services Providers (`app/services/providers.py`)

Patrón Singleton para servicios compartidos usando `@lru_cache`:

**Servicios disponibles:**

- `get_llm()` → GPT-5-nano configurado
- `get_async_qdrant_client()` → Cliente Qdrant asíncrono
- `get_embeddings_model()` → text-embedding-3-small (1536 dims)

**Ventajas:**
- ✅ Una sola instancia por servicio
- ✅ Reutilización de conexiones
- ✅ Mejor rendimiento y uso de memoria

### 4. Router (`app/routers/chat.py`)

Endpoint principal que:
1. Gestiona `thread_id` (genera UUID si es null)
2. Invoca el grafo con `ainvoke` (asíncrono)
3. Extrae la última respuesta del agente
4. Maneja errores con HTTPException

### 5. Main Application (`app/main.py`)

Configuración de FastAPI:
- **CORS:** Permite requests desde frontend (localhost:5173)
- **Router inclusion:** Incluye router de chat
- **Dotenv:** Carga variables de entorno al inicio

---

## 🧪 Testing

### Verificar Conexión a Qdrant

```bash
python -c "
from qdrant_client import AsyncQdrantClient
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

async def test():
    client = AsyncQdrantClient(
        url=os.getenv('QDRANT_URL'),
        api_key=os.getenv('QDRANT_API_KEY')
    )
    collections = await client.get_collections()
    print('✅ Conexión exitosa:', collections)

asyncio.run(test())
"
```

### Probar Endpoint Manualmente

```bash
# Primera interacción (thread_id = null)
curl -X POST http://localhost:8000/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hola", "thread_id": null}'

# Respuesta: {"reply": "...", "thread_id": "abc-123-..."}

# Segunda interacción (mantener contexto)
curl -X POST http://localhost:8000/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "¿Qué me dijiste antes?", "thread_id": "abc-123-..."}'
```

### Verificar Embeddings

```bash
python -c "
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = OpenAIEmbeddings(
    model='text-embedding-3-small',
    dimensions=1536
)

vector = embeddings.embed_query('derecho constitucional')
print(f'✅ Embedding generado: {len(vector)} dimensiones')
"
```

---

## 🐛 Troubleshooting

### ❌ Error: "OPENAI_API_KEY no encontrada"

**Causa:** Variables de entorno no cargadas.

**Solución:**
```bash
# Verificar que .env existe
cat .env | grep OPENAI_API_KEY

# Asegurarse de que dotenv se carga en main.py
# Debe estar ANTES de cualquier import de app.*
```

### ❌ Error: "Qdrant connection failed"

**Causa:** Credenciales incorrectas o URL inválida.

**Solución:**
```bash
# Verificar variables
echo $QDRANT_URL
echo $QDRANT_API_KEY

# Probar conexión directa
python -c "
from qdrant_client import QdrantClient
import os
from dotenv import load_dotenv

load_dotenv()

client = QdrantClient(
    url=os.getenv('QDRANT_URL'),
    api_key=os.getenv('QDRANT_API_KEY')
)
print(client.get_collections())
"
```

### ❌ Error: "FileNotFoundError: SYSTEM_PROMPT_TEXT.md"

**Causa:** Archivo de prompt no encontrado.

**Solución:**
```bash
# Verificar que existe
ls app/agent/prompts/SYSTEM_PROMPT_TEXT.md

# O crear uno básico
mkdir -p app/agent/prompts
echo "Eres un asistente legal experto llamado LuisitoIA." > app/agent/prompts/SYSTEM_PROMPT_TEXT.md
```

### ❌ Error: "Module 'langchain' has no attribute 'chat_models'"

**Causa:** Versión incorrecta de LangChain.

**Solución:**
```bash
pip install --upgrade langchain==1.1.3 langchain-core==1.1.3 langchain-openai==1.1.1
```

### ❌ Puerto 8000 ocupado

**Solución:**
```bash
# Cambiar puerto
uvicorn app.main:app --reload --port 8001

# O matar proceso existente
lsof -ti:8000 | xargs kill -9
```

---

## 🚀 Despliegue en Producción

### Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Copiar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código
COPY . .

# Exponer puerto
EXPOSE 8000

# Comando de inicio
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
```

### Variables de Entorno en Producción

Configurar en tu plataforma (Railway, Render, Fly.io, etc.):

```env
OPENAI_API_KEY=sk-proj-...
QDRANT_URL=https://your-cluster.qdrant.io
QDRANT_API_KEY=your-api-key
QDRANT_COLLECTION=luisitodb
LOG_LEVEL=WARNING
```

### Recomendaciones

> [!IMPORTANT]
> **Consideraciones críticas para producción:**

1. **Workers:** Usar múltiples workers (`--workers 4`)
2. **Secrets Management:** Usar servicios como AWS Secrets Manager o Railway Secrets
3. **Logging:** Configurar logging apropiado (no DEBUG en producción)
4. **Rate Limiting:** Implementar throttling para evitar abuso
5. **HTTPS:** Usar certificados SSL
6. **Health Checks:** Agregar endpoint `/health` para monitoreo
7. **Monitoring:** Integrar con Sentry o similar para tracking de errores

---

## 📊 Métricas del Proyecto

- **Líneas de código:** ~400 líneas
- **Endpoints:** 1 (`POST /v1/chat`)
- **Herramientas LangGraph:** 1 (`retrieve_context`)
- **Servicios Singleton:** 3 (LLM, Qdrant, Embeddings)
- **Dependencias principales:** 15

---

## 🔐 Seguridad

### Checklist de Seguridad

- [ ] `.env` incluido en `.gitignore`
- [ ] API keys nunca en código fuente
- [ ] CORS configurado con orígenes específicos
- [ ] Validación de inputs con Pydantic
- [ ] Logging sin información sensible
- [ ] Rate limiting implementado
- [ ] HTTPS en producción
- [ ] Secrets management configurado

---

## 📝 Próximas Mejoras

- [ ] Agregar tests unitarios con pytest
- [ ] Implementar caché de embeddings
- [ ] Agregar endpoint `/health` para health checks
- [ ] Implementar rate limiting con slowapi
- [ ] Agregar métricas con Prometheus
- [ ] Implementar logging estructurado con structlog
- [ ] Agregar soporte para streaming de respuestas
- [ ] Implementar persistencia de memoria en base de datos

---

## 🤝 Contribuciones

### Estándares de Código

- ✅ **Type hints** en todas las funciones
- ✅ **Docstrings** en funciones públicas
- ✅ **Async/await** para operaciones I/O
- ✅ **Logging apropiado** (INFO, WARNING, ERROR)
- ✅ **Manejo de errores** con try/except
- ✅ **Validación** con Pydantic

### Workflow

1. Crear rama feature: `git checkout -b feature/nueva-funcionalidad`
2. Desarrollar y probar cambios
3. Verificar linting: `flake8 app/`
4. Commit siguiendo [Conventional Commits](https://www.conventionalcommits.org/)
5. Push y crear Pull Request

---

## 📚 Recursos Adicionales

- [Documentación FastAPI](https://fastapi.tiangolo.com/)
- [LangChain Documentation](https://python.langchain.com/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Qdrant Documentation](https://qdrant.tech/documentation/)
- [OpenAI API Reference](https://platform.openai.com/docs/)

---

## 📄 Licencia

Este proyecto es **privado** y pertenece a **Alveroni Digital**.

---

**Desarrollado para Alveroni Digital**

*Última actualización: Diciembre 2025*
