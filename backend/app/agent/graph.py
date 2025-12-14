# agent/graph.py
import os
from langchain_core.messages import SystemMessage
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver # <--- Memoria en RAM para desarrollo

from app.agent.state import AgentState
from app.agent.tools import retrieve_context
from app.services.providers import get_llm

# 1. OBTENER MODELO
llm = get_llm()

# 2. CARGAR SYSTEM PROMPT
# Asegúrate de que la ruta sea correcta o usa un string directo por ahora para evitar error de FileNotFoundError
try:
    current_dir = os.path.dirname(os.path.abspath(__file__))
    prompt_path = os.path.join(current_dir, "prompts", "SYSTEM_PROMPT_TEXT.md")
    with open(prompt_path, "r", encoding="utf-8") as f:
        SYSTEM_PROMPT_TEXT = f.read()
except FileNotFoundError:
    SYSTEM_PROMPT_TEXT = "Eres un asistente legal experto llamado LuisitoIA."

# 3. VINCULAR HERRAMIENTAS
tools = [retrieve_context]
llm_with_tools = llm.bind_tools(tools)

# 4. DEFINICIÓN DE NODOS
# Hacemos el nodo asíncrono para mejor performance en FastAPI
async def agent_node(state: AgentState):
    messages = state["messages"]
    # Anteponemos el system prompt si no está (o dejamos que el LLM lo maneje si lo soporta)
    # Estrategia simple: Inyectarlo en la llamada
    system_message = SystemMessage(content=SYSTEM_PROMPT_TEXT)
    response = await llm_with_tools.ainvoke([system_message] + messages)
    return {"messages": [response]}

tools_node = ToolNode(tools)

# 5. GRAFO
workflow = StateGraph(AgentState)
workflow.add_node("agent", agent_node)
workflow.add_node("tools", tools_node)

workflow.add_edge(START, "agent")
workflow.add_conditional_edges("agent", tools_condition, {"tools": "tools", "__end__": END})
workflow.add_edge("tools", "agent")

# 6. COMPILAR CON MEMORIA
checkpointer = MemorySaver() # Mantiene el historial en RAM basado en thread_id
graph = workflow.compile(checkpointer=checkpointer)