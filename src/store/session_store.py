# src/store/session_store.py
from dataclasses import dataclass, field
from typing import Dict, Any, Optional
import uuid
import time

@dataclass
class Session:
    session_id: str
    created_at: float = field(default_factory=time.time)
    summary: str = ""
    data: Dict[str, Any] = field(default_factory=dict)

class InMemorySessionStore:
    """
    Simple in-memory session store for short-term session memory.
    For production, replace with Redis / DB if needed.
    """
    def __init__(self):
        self.sessions: Dict[str, Session] = {}

    def create_session(self) -> Session:
        sid = str(uuid.uuid4())
        s = Session(session_id=sid)
        self.sessions[sid] = s
        return s

    def get_session(self, session_id: str) -> Optional[Session]:
        return self.sessions.get(session_id)

    def set_data(self, session_id: str, key: str, value: Any) -> None:
        s = self.get_session(session_id)
        if s:
            s.data[key] = value

    def get_data(self, session_id: str, key: str, default=None):
        s = self.get_session(session_id)
        if not s:
            return default
        return s.data.get(key, default)

    def set_summary(self, session_id: str, summary: str) -> None:
        s = self.get_session(session_id)
        if s:
            s.summary = summary

    def get_summary(self, session_id: str) -> str:
        s = self.get_session(session_id)
        return s.summary if s else ""
