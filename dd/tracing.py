"""Langfuse tracing and prompt management. Degrades to no-ops if not configured."""
import os
from contextlib import contextmanager

ENABLED = bool(os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY"))

try:
    if not ENABLED:
        raise ImportError
    from langfuse import get_client, observe
except Exception:
    ENABLED = False

    def observe(*a, **k):
        if len(a) == 1 and callable(a[0]) and not k:
            return a[0]
        return lambda f: f


def fetch_prompt(name):
    if not ENABLED:
        return None
    try:
        return get_client().get_prompt(name, label="production")
    except Exception:
        return None


def set_trace_info(session_id, user_input=None, output=None):
    if not ENABLED:
        return
    try:
        c = get_client()
        c.update_current_trace(session_id=session_id, tags=["debugdetective"],
                               input=user_input, output=output)
    except Exception:
        pass


@contextmanager
def generation(name, model, input, prompt=None):
    """Wraps one model call as a Langfuse generation (linked to the prompt version)."""
    if not ENABLED:
        yield None
        return
    cm = None
    try:
        cm = get_client().start_as_current_observation(
            as_type="generation", name=name, model=model, input=input, prompt=prompt)
        gen = cm.__enter__()
    except Exception:
        yield None
        return
    try:
        yield gen
    finally:
        try:
            cm.__exit__(None, None, None)
        except Exception:
            pass
