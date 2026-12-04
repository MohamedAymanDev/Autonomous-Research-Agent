import os
from pathlib import Path
from dotenv import load_dotenv

# Project Root Directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load Environment Variables
load_dotenv(BASE_DIR / ".env")

# API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


# LLM Configuration
MODEL_NAME = "openai/gpt-oss-120b"
TEMPERATURE = 0.2
MAX_TOKENS = 4096
REASONING_EFFORT = "low"

# Research Configuration
MAX_SEARCH_RESULTS = 5
MAX_AGENT_STEPS = 40


def validate_api_keys():
    """Validate required API keys."""

    missing_keys = []

    if not GROQ_API_KEY:
        missing_keys.append("GROQ_API_KEY")

    if not TAVILY_API_KEY:
        missing_keys.append("TAVILY_API_KEY")

    if missing_keys:
        raise ValueError(
            f"Missing API keys in .env: {', '.join(missing_keys)}"
        )