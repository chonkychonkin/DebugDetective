import tomllib
from openai import OpenAI

s = tomllib.load(open(".streamlit/secrets.toml", "rb"))
print(s["LLM_BASE_URL"], s["LLM_MODEL"], s["LLM_API_KEY"][:12] + "...", len(s["LLM_API_KEY"]))
c = OpenAI(api_key=s["LLM_API_KEY"], base_url=s["LLM_BASE_URL"])
r = c.chat.completions.create(
    model=s["LLM_MODEL"],
    messages=[{"role": "user", "content": "Say hi"}],
    max_completion_tokens=20,
)
print(r.choices[0].message.content)