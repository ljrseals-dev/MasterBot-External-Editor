"""Memory stores for MasterBot External Coder.

Provides a simple interface for short-term conversation memory
and optional file-backed persistence. No secrets should ever be
stored in memory.
"""

from __future__ import annotations

import json
import time
import uuid
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any


class MemoryStore(ABC):
    """Abstract memory store."""

    @abstractmethod
    def add(self, role: str, content: str, metadata: dict[str, Any] | None = None) -> str:
        """Add a message. Returns message id."""

    @abstractmethod
    def get_recent(self, limit: int = 20) -> list[dict[str, Any]]:
        """Return the most recent messages (oldest first)."""

    @abstractmethod
    def clear(self) -> None:
        """Clear all messages."""

    @abstractmethod
    def count(self) -> int:
        """Number of stored messages."""


class InMemoryStore(MemoryStore):
    """Ephemeral in-process memory."""

    def __init__(self, max_messages: int = 200) -> None:
        self._messages: list[dict[str, Any]] = []
        self._max = max(1, max_messages)

    def add(self, role: str, content: str, metadata: dict[str, Any] | None = None) -> str:
        msg_id = str(uuid.uuid4())
        entry = {
            "id": msg_id,
            "role": role,
            "content": content,
            "metadata": metadata or {},
            "ts": time.time(),
        }
        self._messages.append(entry)
        if len(self._messages) > self._max:
            self._messages = self._messages[-self._max :]
        return msg_id

    def get_recent(self, limit: int = 20) -> list[dict[str, Any]]:
        return list(self._messages[-limit:])

    def clear(self) -> None:
        self._messages.clear()

    def count(self) -> int:
        return len(self._messages)


class FileMemoryStore(MemoryStore):
    """Simple JSON-lines file-backed memory."""

    def __init__(self, path: str | Path, max_messages: int = 500) -> None:
        self.path = Path(path)
        self._max = max(1, max_messages)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("", encoding="utf-8")

    def _read_all(self) -> list[dict[str, Any]]:
        lines = self.path.read_text(encoding="utf-8").splitlines()
        result = []
        for line in lines:
            line = line.strip()
            if line:
                try:
                    result.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
        return result

    def _write_all(self, messages: list[dict[str, Any]]) -> None:
        # Keep only the last max_messages
        messages = messages[-self._max :]
        with self.path.open("w", encoding="utf-8") as f:
            for msg in messages:
                f.write(json.dumps(msg, ensure_ascii=False) + "\n")

    def add(self, role: str, content: str, metadata: dict[str, Any] | None = None) -> str:
        msg_id = str(uuid.uuid4())
        entry = {
            "id": msg_id,
            "role": role,
            "content": content,
            "metadata": metadata or {},
            "ts": time.time(),
        }
        messages = self._read_all()
        messages.append(entry)
        self._write_all(messages)
        return msg_id

    def get_recent(self, limit: int = 20) -> list[dict[str, Any]]:
        messages = self._read_all()
        return messages[-limit:]

    def clear(self) -> None:
        self.path.write_text("", encoding="utf-8")

    def count(self) -> int:
        return len(self._read_all())
