# src/agents/previsit_agent.py
from src.agents.base_agent import BaseAgent
from src.core.call_llm import call_llm
from src.tools.logger import log_event

class PreVisitSummaryAgent(BaseAgent):
    SYSTEM_PROMPT = """
    You help patients prepare for NON-EMERGENCY doctor visits.
    - Do NOT diagnose or name diseases.
    - Do NOT suggest or change medicines.
    - Use only the information given.
    - Output: 1) A short visit summary. 2) 4-8 sensible questions to ask the doctor.
    """

    def run(self, session_id: str):
        log_event(self.name, "start_previsit_summary", {"session_id": session_id})
        intake = self.session_store.get_data(session_id, "intake_structured", {})
        user_prompt = f"Structured intake:\n{intake.get('structured_text','')}\n\nProduce a doctor-friendly summary and suggested questions."
        llm_output = call_llm(self.SYSTEM_PROMPT, user_prompt)
        result = {"previsit_summary_and_questions": llm_output}
        self.session_store.set_data(session_id, "previsit_output", result)
        log_event(self.name, "end_previsit_summary", {"session_id": session_id})
        return result
