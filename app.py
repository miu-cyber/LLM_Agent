from openai import OpenAI
from tools import web_search, web_reader, gmail_tool

client = OpenAI(api_key="your_key_here")

TOOLS = {
    "search": web_search.search,
    "read": web_reader.read_url,
    "send_email": gmail_tool.send_email,
}

def run_agent(user_query):
    messages = [
        {"role": "system", "content": "You are an autonomous agent. Plan using ReAct. When needed, call a tool."},
        {"role": "user", "content": user_query},
    ]

    while True:
        response = client.chat.completions.create(
            model="gpt-4.1",
            messages=messages,
            tools=[
                {
                    "name": "search",
                    "description": "Search on web",
                    "parameters": {"type": "object", "properties": {"query": {"type": "string"}}}
                },
                {
                    "name": "read",
                    "description": "Read a webpage",
                    "parameters": {"type": "object", "properties": {"url": {"type": "string"}}}
                },
                {
                    "name": "send_email",
                    "description": "Send email",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "to": {"type": "string"},
                            "subject": {"type": "string"},
                            "body": {"type": "string"}
                        }
                    }
                }
            ]
        )

        msg = response.choices[0].message

        # 如果调用工具
        if msg.tool_calls:
            tool = msg.tool_calls[0]
            fn = TOOLS[tool.function.name]
            result = fn(**tool.function.arguments)
            messages.append({"role": "tool", "content": str(result), "tool_call_id": tool.id})
        else:
            return msg.content
