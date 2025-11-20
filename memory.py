# Simple SQLite-backed memory store for snippets
import sqlite3
from typing import List
from pathlib import Path
from config import SQLITE_PATH


DB_PATH = SQLITE_PATH


class MemoryStore:
def __init__(self, db_path=DB_PATH):
self.db_path = db_path
self._ensure_db()


def _ensure_db(self):
conn = sqlite3.connect(self.db_path)
cur = conn.cursor()
cur.execute(
"""
CREATE TABLE IF NOT EXISTS memory (
id INTEGER PRIMARY KEY AUTOINCREMENT,
text TEXT NOT NULL,
tags TEXT,
created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
"""
)
conn.commit()
conn.close()


def add(self, text: str, tags: str = None):
conn = sqlite3.connect(self.db_path)
cur = conn.cursor()
cur.execute("INSERT INTO memory (text, tags) VALUES (?, ?)", (text, tags))
conn.commit()
conn.close()


def search(self, keyword: str, limit: int = 5) -> List[str]:
conn = sqlite3.connect(self.db_path)
cur = conn.cursor()
q = f"%{keyword}%"
cur.execute("SELECT text FROM memory WHERE text LIKE ? OR tags LIKE ? ORDER BY created_at DESC LIMIT ?", (q, q, limit))
rows = cur.fetchall()
conn.close()
return [r[0] for r in rows]




# Simple usage example (used by agent)
memory = MemoryStore()