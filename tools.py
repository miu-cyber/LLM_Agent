# tools.py
import requests
from bs4 import BeautifulSoup
from openai import OpenAI

client = OpenAI()

# ---------------------------
# Base Tool Class
# ---------------------------

class Tool:
    """Simple tool interface for the agent."""
    name = "base_tool"
    description = "Generic tool"

    def run(self, **kwargs):
        raise NotImplementedError


# ---------------------------
# Web Reader
# ---------------------------

class WebReader(Tool):
    name = "web_read"
    description = "Read a webpage and extract main text."

    def run(self, url: str):
        try:
            res = requests.get(url, timeout=8)
            soup = BeautifulSoup(res.text, "html.parser")

            # Get visible text only
            text = " ".join(t.strip() for t in soup.stripped_strings)
            return text[:5000]  # limit length
        except Exception as e:
            return f"[web_read error] {e}"


# ---------------------------
# LLM Summarizer
# ---------------------------

class Summarizer(Tool):
    name = "summarize"
    description = "Summarize text using an LLM."

    def run(self, text: str, lang: str = "zh"):
        prompt = (
            "Summarize the following text in a concise way.\n\n"
            f"Target language: {lang}\n\n"
            f"Text:\n{text}"
        )

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=200,
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"[summarize error] {e}"


# ---------------------------
# Search Tool (Stub)
# Replace with SerpAPI etc.
# ---------------------------

class SearchTool(Tool):
    name = "search"
    description = "Simple web search (stub). Replace with SerpAPI."

    def run(self, query: str):
        # For MVP: return template result
        return f"[search result for: '{query}']\n(Integrate SerpAPI / Bing API here.)"


# ---------------------------
# Tool Registry
# ---------------------------

TOOLS = {
    "web_read": WebReader(),
    "summarize": Summarizer(),
    "search": SearchTool(),
}


def get_tool(name: str):
    return TOOLS.get(name)
