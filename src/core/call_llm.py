# src/core/call_llm.py
import os
from typing import Optional
import google.genai as genai
from dotenv import load_dotenv

# Load .env file automatically (important for local development)
load_dotenv()

DEFAULT_GEMINI_MODEL = os.getenv("GEMINI_MODEL_NAME", "models/gemini-2.5-flash")

def init_client(api_key: Optional[str] = None):
    key = api_key or os.getenv("GEMINI_API_KEY")
    if not key:
        raise ValueError(
            "GEMINI_API_KEY not set.\n"
            "Fix: Create a .env file in project root:\n"
            "GEMINI_API_KEY=your_key_here\n"
        )
    return genai.Client(api_key=key)

GENAI_CLIENT = init_client()
GEMINI_MODEL = DEFAULT_GEMINI_MODEL

def call_llm(system_prompt: str, user_prompt: str) -> str:
    """
    Calls Gemini and returns plain text output.
    """
    # Combine the system & user messages
    prompt_text = f"{system_prompt.strip()}\n\n---\n\n{user_prompt.strip()}"

    response = GENAI_CLIENT.models.generate_content(
        model=GEMINI_MODEL,
        contents=[{"role": "user", "parts": [{"text": prompt_text}]}],
    )

    return getattr(response, "text", str(response))
