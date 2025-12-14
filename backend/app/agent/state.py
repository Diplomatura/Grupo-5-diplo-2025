# agent/state.py
from langgraph.graph import MessagesState

# En LangGraph v1.x (2025), MessagesState ya incluye la lista de mensajes "messages".
# Si necesitas agregar campos extra, hereda de esta clase.
class AgentState(MessagesState):
    # Puedes agregar contexto extra si lo necesitas, ej:
    # user_id: str
    pass