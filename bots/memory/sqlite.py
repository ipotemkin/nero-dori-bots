"""SQLite-backed conversation memory."""

import sqlite3
from pathlib import Path

from bots.config import MAX_CONTEXT_MESSAGES
from bots.memory.base import ChatMessage, MessageStore


class SQLiteMessageStore(MessageStore):
    """Persist chat context in SQLite across restarts."""

    @property
    def keeps_context(self) -> bool:
        return True

    def __init__(self, db_path: Path) -> None:
        self._db_path = db_path
        self._db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self._db_path)

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    role TEXT NOT NULL,
                    content TEXT NOT NULL
                )
                """
            )

    def load(self) -> list[ChatMessage]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT role, content
                FROM messages
                ORDER BY id DESC
                LIMIT ?
                """,
                (MAX_CONTEXT_MESSAGES,),
            ).fetchall()
        rows.reverse()
        return [{"role": role, "content": content} for role, content in rows]

    def save(self, messages: list[ChatMessage]) -> None:
        trimmed = messages[-MAX_CONTEXT_MESSAGES:]
        with self._connect() as conn:
            conn.execute("DELETE FROM messages")
            conn.executemany(
                "INSERT INTO messages (role, content) VALUES (?, ?)",
                [(msg["role"], msg["content"]) for msg in trimmed],
            )

    def clear(self) -> None:
        with self._connect() as conn:
            conn.execute("DELETE FROM messages")
