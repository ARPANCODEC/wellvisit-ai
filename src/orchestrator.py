# src/orchestrator.py
from src.store.session_store import InMemorySessionStore
from src.agents.intake_agent import IntakeAgent
from src.agents.safety_agent import SafetyAgent
from src.agents.previsit_agent import PreVisitSummaryAgent
from src.agents.context_compaction_agent import ContextCompactionAgent
from src.agents.postvisit_agent import PostVisitExplanationAgent

# Global session store used by the app
SESSION_STORE = InMemorySessionStore()

def run_previsit_workflow(raw_input: dict):
    session = SESSION_STORE.create_session()
    sid = session.session_id

    intake = IntakeAgent("IntakeAgent", SESSION_STORE)
    safety = SafetyAgent("SafetyAgent", SESSION_STORE)
    previsit = PreVisitSummaryAgent("PreVisitSummaryAgent", SESSION_STORE)
    context = ContextCompactionAgent("ContextCompactionAgent", SESSION_STORE)

    intake_res = intake.run(sid, raw_input=raw_input)
    symptoms = raw_input.get("symptoms", "")
    safety_res = safety.run(sid, text_to_check=symptoms)
    if safety_res["is_emergency"]:
        return {"session_id": sid, "emergency": True, "safety_message": safety_res["message"]}

    previsit_res = previsit.run(sid)
    context_res = context.run(sid)
    return {
        "session_id": sid,
        "emergency": False,
        "intake_result": intake_res,
        "previsit_result": previsit_res,
        "context_result": context_res
    }

def run_postvisit_workflow(session_id: str, doctor_notes: str):
    postvisit = PostVisitExplanationAgent("PostVisitExplanationAgent", SESSION_STORE)
    return postvisit.run(session_id, doctor_notes=doctor_notes)
