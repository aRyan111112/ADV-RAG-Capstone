
from functools import lru_cache
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
import config


@lru_cache(maxsize=1)
def get_chat_model() -> ChatGoogleGenerativeAI:
    """
    Create (or reuse) the Google Gemini chat model.

    The chat model is used for:
    1. Generating alternative versions of user queries.
    2. Generating final answers using retrieved context.

    Returns:
        A configured Gemini chat model.

    Raises:
        ValueError: If GOOGLE_API_KEY is missing.
    """
    config.check_google_key()

    return ChatGoogleGenerativeAI(
        model=config.GOOGLE_CHAT_MODEL,
        temperature=config.LLM_TEMPERATURE,
        google_api_key=config.GOOGLE_API_KEY,
    )


@lru_cache(maxsize=1)
def get_embedding_model() -> GoogleGenerativeAIEmbeddings:
    """
    Create (or reuse) the Google Gemini embedding model.

    Converts text into numerical vectors for semantic search
    in the vector database.

    Returns:
        A configured Google embedding model.

    Raises:
        ValueError: If GOOGLE_API_KEY is missing.
    """
    config.check_google_key()

    return GoogleGenerativeAIEmbeddings(
        model=config.GOOGLE_EMBEDDING_MODEL,
        google_api_key=config.GOOGLE_API_KEY,
    )
