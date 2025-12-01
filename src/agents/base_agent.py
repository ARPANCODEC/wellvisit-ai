# src/agents/base_agent.py
from typing import Dict, Any
from src.store.session_store import InMemorySessionStore

class BaseAgent:
    def __init__(self, name: str, session_store: InMemorySessionStore):
        self.name = name
        self.session_store = session_store

    def run(self, session_id: str, **kwargs) -> Dict[str, Any]:
        raise NotImplementedError
