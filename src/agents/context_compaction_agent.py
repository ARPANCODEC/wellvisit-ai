# src/agents/context_compaction_agent.py
from src.agents.base_agent import BaseAgent
from src.core.call_llm import call_llm
from src.tools.logger import log_event

class ContextCompactionAgent(BaseAgent):
    SYSTEM_PROMPT = """
    Summarize the non-emergency visit context in 3-5 sentences. Do NOT diagnose.
    """

    def run(self, session_id: str):
        log_event(self.name, "start_context_compaction", {"session_id": session_id})
        intake = self.session_store.get_data(session_id, "intake_structured", {})
        previsit = self.session_store.get_data(session_id, "previsit_output", {})
        user_prompt = f"Intake:\n{intake.get('structured_text','')}\n\nPrevisit:\n{previsit.get('previsit_summary_and_questions','')}\n\nProduce a short session summary."
        summary = call_llm(self.SYSTEM_PROMPT, user_prompt)
        self.session_store.set_summary(session_id, summary)
        log_event(self.name, "end_context_compaction", {"session_id": session_id})
        return {"session_summary": summary}
