LLM Agent (Auto-Task Execution Agent)

A minimal yet powerful agentic system that can automatically read webpages、summarize content、perform search、call APIs、计划任务并执行。

🚀 Features

Web Reading：自动抓取网页文本

Summarization：自动生成中文/英文总结

Search Tool：调用搜索 API + 推理

API Calling：可扩展 Gmail / Google Calendar / 自定义 API

Agentic Planning：ReAct + Tool Calling 自动决策

Memory Module：可扩展长期/短期记忆

Language Auto Switch Agent（可根据输入自动切换中英输出）
```
🧱 Project Structure
llm-agent/
│
├── app.py               # Main FastAPI entry
├── agent/
│   ├── agent.py         # Core agent logic (ReAct + tool calling)
│   ├── tools.py         # Tool implementations (web reader, search, summary)
│   └── memory.py        # Simple memory module (可扩展)
│
├── requirements.txt
└── README.md
```
⚙️ Tech Stack

FastAPI

OpenAI / Anthropic Models

LangChain-style Tool Interface (轻量实现)

ReAct + Agentic Loop

BeautifulSoup / Requests

▶️ Quick Start
1. Install dependencies
pip install -r requirements.txt

2. Add API key
export OPENAI_API_KEY=your_key_here

3. Run the server
python app.py

4. Try the agent
curl -X POST http://localhost:8000/agent \
  -H "Content-Type: application/json" \
  -d '{"task": "帮我读 https://example.com 并总结成50字"}'

🛠️ Tools Included
Tool	Function
web_read(url)	抓取网页文本
search(query)	自动搜索（可换成 SerpAPI）
summarize(text)	LLM 总结
memory.add()	简单记忆模块

所有工具都可自由添加或替换。

📌 Example Prompt

“读一下这个网页并总结成两段： https://example.com

顺便告诉我里面出现最多的关键词。”

Agent 会自动：
1）读网页
2）提取文本
3）总结
4）统计关键词
5）生成输出
```
# 🧠 Autonomous LLM Agent (ReAct + Tool Calling + FastAPI)

A fully functional **autonomous AI agent** that can plan, search, read the web, store memory, and take real-world actions (email + calendar events) using a **multi-agent architecture**.

This project demonstrates how to build a minimal but production-style LLM Agent system using:
- **ReAct-style planning**
- **Tool calling**
- **Web search + Web scraping**
- **Memory module**
- **API-trigger workflows**
- **FastAPI backend**

Suitable for both research and real automation tasks.

---

## ✨ Features

### 🔹 1. Multi-Step Planning (ReAct)
A Planner Agent uses an LLM to:
- Decompose user goals  
- Generate a structured JSON plan  
- Choose appropriate tools  
- Execute sequential steps  

Example plan:
```json
[
  {"id": 1, "action": "search", "args": {"query": "OpenAI news"}, "description": "Search for updates"},
  {"id": 2, "action": "read", "args": {"url": "https://example.com"}, "description": "Read webpage"},
  {"id": 3, "action": "send_email", "args": {"to": "user@gmail.com", "subject": "Summary", "body": "..." }}
]
```