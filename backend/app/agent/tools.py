import os
import logging
from typing import List, Dict, Tuple, Any
from pydantic import BaseModel, Field
from langchain_core.tools import tool
from qdrant_client import models

# Importamos servicios desde nuestra fábrica corregida
from app.services.providers import get_async_qdrant_client, get_embeddings_model
from app.services.providers import get_llm


# Logger configurado
logger = logging.getLogger(__name__)

class RetrieveContextInput(BaseModel):
    """Esquema de entrada para la búsqueda en la base de datos vectorial."""
    query_text: str = Field(
        ...,
        description="Consulta legal, conceptos jurídicos o términos clave."
    )

@tool(args_schema=RetrieveContextInput, response_format="content_and_artifact")
async def retrieve_context(query_text: str) -> Tuple[str, List[Dict[str, Any]]]:
    """
    Recupera obras jurídicas de la librería Alveroni usando Qdrant Cloud.
    Retorna fragmentos agrupados por obra.
    """
    
    # Obtenemos clientes (Singletons)
    client = get_async_qdrant_client()
    embeddings = get_embeddings_model()

    collection_name = os.getenv("QDRANT_COLLECTION", "luisitodb")
    results_text = []
    artifacts = []

    try:
        # 1. Generar embedding (Asíncrono)
        query_vector = await embeddings.aembed_query(query_text)

        # 2. Búsqueda Agrupada (Mejor práctica para documentos legales)
        logger.info(f"Ejecutando búsqueda agrupada para: '{query_text[:50]}...'")
        
        groups_result = await client.query_points_groups(
            collection_name=collection_name,
            query=models.NearestQuery(nearest=query_vector),
            group_by="id_doc",
            limit=3,      # 3 Obras
            group_size=10, # 10 Fragmentos por obra
            with_payload=True,
            with_vectors=False
        )

        for group in groups_result.groups:
            hits = group.hits
            if not hits:
                continue

            first_hit = hits[0]
            doc_id = str(group.id)
            titulo = first_hit.payload.get("titulo", "Título no disponible")
            autores = first_hit.payload.get("autores", "Autor desconocido")

            context_block = f"--- OBRA: {titulo} (ID: {doc_id}) ---\n"
            context_block += f"Autores: {autores}\nFRAGMENTOS:\n"
            
            for hit in hits:
                content = hit.payload.get("page_content", "").strip()
                context_block += f"> {content}\n"

            results_text.append(context_block)
            
            # Artifacts para UI
            artifacts.append({
                "source_id": doc_id,
                "title": titulo,
                "authors": autores,
                "score": first_hit.score
            })

    except Exception as e:
        logger.error(f"Error en retrieve_context (Grouping): {e}", exc_info=True)
        return f"Error al consultar la base de datos: {str(e)}", []

    # 3. Fallback: Búsqueda Plana con API Moderna (query_points)
    if not results_text:
        logger.warning("Búsqueda agrupada vacía. Ejecutando fallback plano.")
        try:
            # CORRECCIÓN: Usamos query_points (Unified API 2025) en lugar de 'search'
            search_result = await client.query_points(
                collection_name=collection_name,
                query=query_vector, 
                limit=3,
                with_payload=True
            )
            
            for point in search_result.points:
                content = point.payload.get('page_content', '')
                titulo = point.payload.get('titulo', 'Sin título')
                
                results_text.append(f"Fragmento: {content}")
                artifacts.append({
                    "title": titulo, 
                    "type": "fallback",
                    "score": point.score
                })
                
        except Exception as e2:
            logger.critical(f"Error crítico en fallback Qdrant: {e2}", exc_info=True)
            return "Error de conexión crítico.", []

    if not results_text:
        return "No se encontraron resultados relevantes.", []

    return "\n\n".join(results_text), artifacts