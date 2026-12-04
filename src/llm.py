from langchain_groq import ChatGroq

from src.config import (
    GROQ_API_KEY,
    MODEL_NAME,
    TEMPERATURE,
    MAX_TOKENS,
    REASONING_EFFORT,
    validate_api_keys
)


def initialize_llm():
    """Initialize and return the Groq language model."""

    validate_api_keys()

    llm = ChatGroq(
        model=MODEL_NAME,
        api_key=GROQ_API_KEY,
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS,
        reasoning_effort=REASONING_EFFORT
    )

    return llm