# src/agents/intake_agent.py
from src.agents.base_agent import BaseAgent
from src.core.call_llm import call_llm
from src.tools.logger import log_event

class IntakeAgent(BaseAgent):
    SYSTEM_PROMPT = """
    You are an assistant that structures patient information for a NON-EMERGENCY doctor visit.
    - Do NOT diagnose or guess diseases.
    - Do NOT recommend or change medicines.
    - Only organize the user-provided information into structured fields.
    """

    def run(self, session_id: str, raw_input: dict):
        log_event(self.name, "start_intake", {"session_id": session_id})
        user_prompt = f"User input:\n{raw_input}\n\nExtract fields: age, gender, doctor_type, visit_type, symptoms, current_medications, past_history, concerns. Return a short markdown summary."
        llm_output = call_llm(self.SYSTEM_PROMPT, user_prompt)
        structured = {"raw_input": raw_input, "structured_text": llm_output}
        self.session_store.set_data(session_id, "intake_structured", structured)
        log_event(self.name, "end_intake", {"session_id": session_id})
        return structured
