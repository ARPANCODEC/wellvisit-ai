# src/agents/safety_agent.py
from src.agents.base_agent import BaseAgent
from src.tools.emergency_detector import is_emergency
from src.tools.logger import log_event

class SafetyAgent(BaseAgent):
    def run(self, session_id: str, text_to_check: str):
        log_event(self.name, "start_safety_check", {"session_id": session_id})
        emergency = is_emergency(text_to_check)
        if emergency:
            msg = ("Your description includes symptoms that could indicate an emergency. "
                   "Please seek immediate medical help or contact your local emergency number. "
                   "This assistant cannot help with emergency situations.")
            log_event(self.name, "emergency_detected", {"session_id": session_id})
            result = {"is_emergency": True, "message": msg}
        else:
            log_event(self.name, "no_emergency", {"session_id": session_id})
            result = {"is_emergency": False, "message": "No emergency detected."}
        self.session_store.set_data(session_id, "safety_result", result)
        return result
