from langchain_groq import ChatGroq
from config.setting import GROQ_API_KEY

from core.logger import logger

_llm_instance = None

def get_llm():
    global _llm_instance

    if _llm_instance is None:
        logger.info("Creating Groq LLM instance")
        _llm_instance = ChatGroq(
            model="llama-3.1-8b-instant",
            groq_api_key=GROQ_API_KEY,
            temperature=0.2,
            max_tokens=1500,
        )
    else:
        logger.info("Reusing existing Groq LLM instance")

    return _llm_instance