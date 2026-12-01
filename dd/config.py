"""Loads secrets (Streamlit secrets or env vars) into the environment."""
import os

KEYS = ["LLM_API_KEY", "LLM_BASE_URL", "LLM_MODEL", "LANGFUSE_PUBLIC_KEY",
        "LANGFUSE_SECRET_KEY", "LANGFUSE_HOST", "LLM_REASONING", "LLM_FORCE_TOOL"]


def _load():
    try:
        import streamlit as st
        for k in KEYS:
            if k not in os.environ and k in st.secrets:
                os.environ[k] = str(st.secrets[k])
    except Exception:
        pass


_load()
BASE_URL = os.getenv("LLM_BASE_URL", "https://aiki-labs.up.railway.app/api/v1")
MODEL = os.getenv("LLM_MODEL", "gpt-6-luna")
# Course budget is small (1 AK ~ 100 input or 20 output tokens), so keep turns lean.
MAX_TURNS_PER_SESSION = 15
# Optional speed knobs for providers with "thinking" models (e.g. Gemini): set LLM_REASONING = "low"
REASONING = os.getenv("LLM_REASONING", "")
FORCE_TOOL = os.getenv("LLM_FORCE_TOOL", "") == "1"  # forces a tool call on step 0 (slower)
MAX_OUTPUT_TOKENS = 800
HISTORY_MESSAGES = 6
MAX_INPUT_CHARS = 3000
MAX_FILE_CHARS = 4000
