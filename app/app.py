# app/app.py
# Streamlit UI for WellVisit AI
# Add project root to sys.path so imports like `from src...` work reliably
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
from src.orchestrator import run_previsit_workflow, run_postvisit_workflow, SESSION_STORE
from src.tools.logger import get_logs
from src.evaluation import evaluate_safety, evaluate_disclaimer

st.set_page_config(page_title="WellVisit AI", layout="centered")
st.title("WellVisit AI — Non-Emergency Visit Assistant")
st.markdown("**This tool does NOT provide medical advice.** It helps you prepare and understand doctor visits.")

tab1, tab2, tab3 = st.tabs(["Pre-Visit", "Post-Visit", "Observability / Eval"])

with tab1:
    st.header("Pre-Visit Preparation")
    age = st.text_input("Age (optional)")
    gender = st.text_input("Gender (optional)")
    doctor_type = st.text_input("Type of doctor", value="General physician")
    visit_type = st.selectbox("Visit type", ["First-time", "Follow-up"])
    symptoms = st.text_area("Describe your symptoms", height=120)
    meds = st.text_area("Current medications (if any)", height=80)
    past_history = st.text_area("Past medical history (optional)", height=80)
    concerns = st.text_area("Concerns / What to ask", height=80)

    if st.button("Generate Pre-Visit Summary"):
        raw = {
            "age": age, "gender": gender, "doctor_type": doctor_type,
            "visit_type": visit_type, "symptoms": symptoms, "current_medications": meds,
            "past_history": past_history, "concerns": concerns
        }
        res = run_previsit_workflow(raw)
        if res["emergency"]:
            st.error(res["safety_message"])
        else:
            st.success("Pre-visit summary generated.")
            st.markdown(res["previsit_result"]["previsit_summary_and_questions"])
            st.markdown("**Session ID:** `" + res["session_id"] + "`")
            st.markdown("**Context summary:**")
            st.markdown(res["context_result"]["session_summary"])

with tab2:
    st.header("Post-Visit Explanation")
    sid = st.text_input("Session ID (paste from pre-visit; optional)")
    doctor_notes = st.text_area("Paste what the doctor told you (in your own words)", height=200)
    if st.button("Explain My Doctor's Advice"):
        if not doctor_notes.strip():
            st.warning("Please paste or type what your doctor told you.")
        else:
            if not sid:
                # create minimal session
                s = SESSION_STORE.create_session()
                SESSION_STORE.set_summary(s.session_id, "No pre-visit context provided.")
                sid_use = s.session_id
            else:
                sid_use = sid
            res = run_postvisit_workflow(sid_use, doctor_notes)
            st.markdown(res["postvisit_explanation"])

with tab3:
    st.header("Observability and Evaluation")
    st.subheader("Recent logs")
    logs = get_logs()
    st.write(logs[-20:])
    st.subheader("Automated evaluation")
    st.write("Safety test (should be True):", evaluate_safety())
    st.write("Disclaimer test (should be True):", evaluate_disclaimer())
