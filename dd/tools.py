"""Agent tools. Student code is parsed, never executed."""
import ast

TOOLS = [
    {"name": "lookup_error",
     "description": "Search the DebugDetective knowledge base (common errors, causes, guiding questions, debugging habits). Call before explaining an error or bug pattern.",
     "input_schema": {"type": "object", "properties": {
         "query": {"type": "string", "description": "Error name/message or bug symptom, e.g. 'IndexError list index out of range'"}},
         "required": ["query"]}},
    {"name": "syntax_check",
     "description": "Parse Python code to find syntax errors. Does NOT run the code.",
     "input_schema": {"type": "object", "properties": {
         "code": {"type": "string", "description": "Python source code"}}, "required": ["code"]}},
    {"name": "log_bug",
     "description": "Record a solved bug in the student's Bug Journal. Call once after the student confirms the fix.",
     "input_schema": {"type": "object", "properties": {
         "bug": {"type": "string", "description": "What the bug was"},
         "lesson": {"type": "string", "description": "Key lesson in one sentence"}},
         "required": ["bug", "lesson"]}},
]


def run_tool(name, args, ctx):
    try:
        if name == "lookup_error":
            hits = ctx["kb"].search(str(args.get("query", ""))[:300], k=2)
            if not hits:
                return "No matching entry found in the knowledge base."
            return "\n\n".join(f"[{h['source']} | {h['title']}]\n{h['text']}" for h in hits)
        if name == "syntax_check":
            code = str(args.get("code", ""))[:6000]
            try:
                ast.parse(code)
                return "No syntax errors found. (This does not mean the logic is correct.)"
            except SyntaxError as e:
                return f"SyntaxError: {e.msg} at line {e.lineno}, column {e.offset}."
        if name == "log_bug":
            entry = f"Bug: {str(args.get('bug',''))[:200]} | Lesson: {str(args.get('lesson',''))[:200]}"
            ctx["journal"].append(entry)
            return "Logged to the Bug Journal."
    except Exception as e:  # tools must never crash the loop
        return f"Tool error: {type(e).__name__}"
    return "Unknown tool."


def _to_openai(tools):
    return [{"type": "function", "function": {"name": t["name"], "description": t["description"],
                                              "parameters": t["input_schema"]}} for t in tools]


TOOLS_OPENAI = _to_openai(TOOLS)
