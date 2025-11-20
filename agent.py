import json
from tools import web_search, web_reader, gmail_tool, calendar_tool
from memory.memory_store import memory
from config import OPENAI_API_KEY, OPENAI_MODEL
import openai


openai.api_key = OPENAI_API_KEY




TOOL_MAP = {
"search": web_search.search,
"read": web_reader.read_url,
"send_email": gmail_tool.send_email,
"create_event": calendar_tool.create_event,
"memory_add": lambda text, tags=None: memory.add(text, tags),
"memory_search": lambda keyword, limit=5: memory.search(keyword, limit)
}




EXECUTOR_SYSTEM_PROMPT = """
You are the Executor agent. You receive a plan (list of steps). Execute each step by calling the corresponding tool in TOOL_MAP. After each tool result, produce a short observation text that will be sent back to the Planner/LLM to decide next steps.
Return the final aggregated summary when finished.
"""




def execute_plan(plan: list, user_task: str) -> dict:
observations = []


for step in plan:
action = step.get("action")
args = step.get("args", {})
fn = TOOL_MAP.get(action)
if fn is None:
obs = {"step_id": step.get("id"), "error": f"Unknown tool: {action}"}
observations.append(obs)
continue


try:
# Call tool — handle both dict args and positional
if isinstance(args, dict):
result = fn(**args)
elif isinstance(args, list):
result = fn(*args)
else:
result = fn(args)
except Exception as e:
result = {"error": str(e)}


obs = {"step_id": step.get("id"), "action": action, "result": result}
observations.append(obs)


# After running steps, ask LLM to synthesize results into a summary
messages = [
{"role": "system"