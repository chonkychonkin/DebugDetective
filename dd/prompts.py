"""System prompt: fetched from Langfuse (versioned) with a local fallback file."""
from pathlib import Path
from tracing import fetch_prompt

PROMPT_NAME = "debugdetective-system"
_LOCAL = Path(__file__).parent / "prompts" / "debugdetective_system.txt"


def build_system(variables: dict):
    """Returns (system_text, langfuse_prompt_obj_or_None)."""
    lf_prompt = fetch_prompt(PROMPT_NAME)
    if lf_prompt is not None:
        try:
            return lf_prompt.compile(**variables), lf_prompt
        except Exception:
            pass
    text = _LOCAL.read_text(encoding="utf-8")
    for k, v in variables.items():
        text = text.replace("{{" + k + "}}", str(v))
    return text, None
