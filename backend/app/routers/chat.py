# app/routers/chat.py
from fastapi import APIRouter, HTTPException
from uuid import uuid4
from app.models.schemas import ChatRequest, ChatResponse
from app.agent.graph import graph


router = APIRouter()

@router.post("/v1/chat", response_model=ChatResponse)
async def chat_endpoint(payload: ChatRequest):
    
    # 1. Gestión del Thread ID
    thread_id = payload.thread_id or str(uuid4())
    
    # Configuración del hilo para LangGraph
    config = {"configurable": {"thread_id": thread_id}}

    # 2. Invocar al Agente (LangGraph)
    # Usamos ainvoke para obtener la respuesta final.
    # El input debe coincidir con el esquema de AgentState ("messages")
    input_message = {"messages": [("user", payload.message)]}

    try:
        # Ejecución asíncrona del grafo
        result = await graph.ainvoke(input_message, config=config)
        
        # 3. Extraer la última respuesta del asistente
        # result["messages"] contiene todo el historial. Tomamos el último.
        last_message = result["messages"][-1]
        reply_content = last_message.content

        return ChatResponse(
            reply=str(reply_content),
            thread_id=thread_id,
        )

    except Exception as e:
        # Manejo de errores básico para depuración
        raise HTTPException(status_code=500, detail=f"Error en el agente: {str(e)}")