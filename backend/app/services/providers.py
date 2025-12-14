import os
import logging
from functools import lru_cache

# LangChain Core & OpenAI (Stack 2025)
from langchain.chat_models import init_chat_model
from langchain_openai import OpenAIEmbeddings
from langchain_core.language_models import BaseChatModel
from langchain_core.embeddings import Embeddings

# Qdrant: Usamos la versión Async para que funcione con tu tools.py
from qdrant_client import AsyncQdrantClient

# Configuración de logs
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@lru_cache(maxsize=1)
def get_llm() -> BaseChatModel:
    """
    Inicializa GPT-5-nano con los parámetros estrictos solicitados.
    """
    if "OPENAI_API_KEY" not in os.environ:
        logger.error("OPENAI_API_KEY no encontrada.")
        raise ValueError("OPENAI_API_KEY es requerida.")

    logger.info(
        "Inicializando LLM: GPT-5-nano (Reasoning: Low, Stream Usage: True)")

    # Parámetros EXACTOS provistos por el usuario (Nov 2025)
    model = init_chat_model(
        "gpt-5-nano",
        model_provider="openai",
        stream_usage=True,
        reasoning_effort="low",
        verbosity="low"
    )

    return model


@lru_cache(maxsize=1)
def get_async_qdrant_client() -> AsyncQdrantClient:
    """
    Cliente Qdrant Cloud ASÍNCRONO.
    Nota: Aunque la configuración es igual al cliente síncrono,
    usamos AsyncQdrantClient porque tus tools usan 'await'.
    """
    url = os.environ.get("QDRANT_URL")
    api_key = os.environ.get("QDRANT_API_KEY")

    if not url or not api_key:
        raise ValueError("QDRANT_URL y QDRANT_API_KEY son requeridos.")

    logger.info("Conectando a Qdrant Cloud (Async)...")

    client = AsyncQdrantClient(
        url=url,
        api_key=api_key
    )

    return client


@lru_cache(maxsize=1)
def get_embeddings_model() -> Embeddings:
    """
    Configuración correcta para dimensión 1536: text-embedding-3-small
    """
    return OpenAIEmbeddings(
        model="text-embedding-3-small",  # CORREGIDO: Modelo nativo para 1536
        dimensions=1536
    )
