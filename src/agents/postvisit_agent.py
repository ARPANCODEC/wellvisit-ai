# src/agents/postvisit_agent.py
from src.agents.base_agent import BaseAgent
from src.core.call_llm import call_llm
from src.tools.logger import log_event

class PostVisitExplanationAgent(BaseAgent):
    SYSTEM_PROMPT = """
    Rephrase a doctor's instructions in simple language.
    - Do NOT add medical advice.
    - Extract lists of tests, medicines, lifestyle instructions.
    - Always append: "This is a simplification ... not medical advice. Always follow your doctor's instructions."
    """

    def run(self, session_id: str, doctor_notes: str):
        log_event(self.name, "start_postvisit_explanation", {"session_id": session_id})
        context = self.session_store.get_summary(session_id)
        user_prompt = (
            f"Context:\n{context}\n\nDoctor notes:\n{doctor_notes}\n\n"
            "Rephrase simply and extract lists."
        )
        llm_output = call_llm(self.SYSTEM_PROMPT, user_prompt)
        result = {"postvisit_explanation": llm_output}
        self.session_store.set_data(session_id, "postvisit_output", result)
        log_event(self.name, "end_postvisit_explanation", {"session_id": session_id})
        return result
