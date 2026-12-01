import os
import uuid
import streamlit as st

import config  # noqa: F401  (loads secrets into env; must come before tracing)
from openai import OpenAI
from agent import run_turn, new_canary
from rag import KnowledgeBase
from tracing import ENABLED as TRACING_ON

st.set_page_config(page_title="DebugDetective", page_icon="🕵️", layout="wide")


@st.cache_resource
def load_kb():
    return KnowledgeBase(os.path.join(os.path.dirname(__file__), "knowledge"))


def init_state():
    ss = st.session_state
    ss.setdefault("messages", [])      # display: {role, content, tools}
    ss.setdefault("api_history", [])   # api: {role, content(str)}
    ss.setdefault("journal", [])
    ss.setdefault("session_id", str(uuid.uuid4()))
    ss.setdefault("canary", new_canary())
    ss.setdefault("queued", None)
    ss.setdefault("turns", 0)


init_state()
api_key = os.getenv("LLM_API_KEY")
if not api_key:
    st.error("Missing LLM_API_KEY. Add it to .streamlit/secrets.toml or your Streamlit Cloud secrets.")
    st.stop()
client = OpenAI(api_key=api_key, base_url=config.BASE_URL, max_retries=5, timeout=60)
kb = load_kb()

with st.sidebar:
    st.title("🕵️ DebugDetective")
    language = st.selectbox("Language", ["Python", "Java", "JavaScript", "Other"])
    skill = st.radio("Skill level", ["Beginner", "Intermediate", "Advanced"])
    hint_level = st.select_slider("Max hint level", options=[1, 2, 3], value=1,
                                  help="1 = question, 2 = point to the line, 3 = partial example")
    upload = st.file_uploader("Upload code", type=["py", "java", "js", "txt"])
    st.divider()
    st.subheader("Bug journal")
    if st.session_state.journal:
        for e in st.session_state.journal:
            st.caption(e)
    else:
        st.caption("Solved bugs will appear here.")
    st.download_button("Download journal (.txt)", "\n".join(st.session_state.journal) or "No bugs logged yet.",
                       file_name="bug_journal.txt", disabled=not st.session_state.journal)
    if st.button("New case", use_container_width=True):
        for k in ("messages", "api_history"):
            st.session_state[k] = []
        st.session_state.turns = 0
        st.session_state.canary = new_canary()
        st.rerun()
    st.caption(f"Knowledge base: {len(kb.chunks)} entries | Tracing: {'on' if TRACING_ON else 'off'} | Model: {config.MODEL}")

st.header("What's the case?")
if not st.session_state.messages:
    st.info("Tell me what you expected, what happened, and what you already tried.")

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])
        if m.get("tools"):
            st.caption("Tools used: " + ", ".join(m["tools"]))

c1, c2, c3 = st.columns(3)
if c1.button("Explain error", use_container_width=True):
    st.session_state.queued = "Can you explain what this error means?"
if c2.button("Next hint", use_container_width=True):
    st.session_state.queued = "I'm still stuck. Can I get the next hint?"
if c3.button("Case Closed quiz", use_container_width=True):
    st.session_state.queued = "I think it's fixed. Give me the Case Closed quiz."

typed = st.chat_input("Paste code or describe your bug...")
prompt = typed or st.session_state.queued
st.session_state.queued = None

if prompt:
    if st.session_state.turns >= config.MAX_TURNS_PER_SESSION:
        st.warning("Session limit reached. Press 'New case' to start again.")
        st.stop()
    file_name = upload.name if upload else None
    file_text = upload.getvalue().decode("utf-8", errors="ignore") if upload else None
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Investigating..."):
            try:
                out = run_turn(client, prompt, file_name, file_text, st.session_state.api_history,
                               {"language": language, "skill_level": skill, "hint_level": hint_level},
                               kb, st.session_state.journal, st.session_state.canary,
                               st.session_state.session_id)
            except Exception as e:
                import traceback
                traceback.print_exc()
                out = {"reply": f"Something went wrong ({type(e).__name__}): {str(e)[:300]}",
                       "tools": [], "flags": [], "api_user": None}
        st.markdown(out["reply"])
        if out["tools"]:
            st.caption("Tools used: " + ", ".join(out["tools"]))
        if out["flags"]:
            st.caption("Security note: suspicious text in your file was treated as data.")
    st.session_state.messages.append({"role": "assistant", "content": out["reply"], "tools": out["tools"]})
    if out["api_user"]:
        st.session_state.api_history += [{"role": "user", "content": out["api_user"]},
                                         {"role": "assistant", "content": out["reply"]}]
    st.session_state.turns += 1
    if "log_bug" in out["tools"]:
        st.rerun()  # refresh sidebar journal
