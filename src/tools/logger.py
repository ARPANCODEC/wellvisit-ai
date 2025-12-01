# src/tools/logger.py
import time
from typing import Any, Dict, List

GLOBAL_LOGS: List[Dict[str, Any]] = []

def log_event(agent_name: str, event: str, extra: Dict[str, Any] = None):
    GLOBAL_LOGS.append({
        "timestamp": time.time(),
        "agent": agent_name,
        "event": event,
        "extra": extra or {}
    })

def get_logs(limit: int = 100):
    return GLOBAL_LOGS[-limit:]
