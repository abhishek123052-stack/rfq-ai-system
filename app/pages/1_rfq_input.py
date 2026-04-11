import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import streamlit as st
from app.components.utils import initialize_session_state, generate_questionnaire

initialize_session_state()

st.title("1. RFQ Input & Questionnaire")
st.markdown(
    "Capture structured RFQ details and generate vendor questions directly from the requirement statement."
)

rfq_fields = st.session_state.get("rfq_fields", {
    "title": "",
    "general_info": "",
    "scope_of_work": "",
    "line_items": "",
    "timeline": "",
    "compliance_requirements": "",
    "evaluation_criteria": "",
    "budget": "",
})
with st.form("rfq_form"):
    title = st.text_input("RFQ title", value=rfq_fields.get("title", ""))
    general_info = st.text_area(
        "General information",
        value=rfq_fields.get("general_info", ""),
        height=120,
        placeholder="Describe the opportunity, buyer context, and overall objective.",
    )
    scope_of_work = st.text_area(
        "Scope of work",
        value=rfq_fields.get("scope_of_work", ""),
        height=120,
        placeholder="Describe the required scope, deliverables, or services.",
    )
    line_items = st.text_area(
        "Line items / requests",
        value=rfq_fields.get("line_items", ""),
        height=100,
        placeholder="List requested items, quantities, or functional areas.",
    )
    timeline = st.text_input(
        "Timeline / milestones",
        value=rfq_fields.get("timeline", ""),
        placeholder="e.g. 12 weeks from contract signature.",
    )
    compliance_requirements = st.text_area(
        "Compliance requirements",
        value=rfq_fields.get("compliance_requirements", ""),
        height=100,
        placeholder="List compliance, security, or quality requirements.",
    )
    evaluation_criteria = st.text_area(
        "Evaluation criteria",
        value=rfq_fields.get("evaluation_criteria", ""),
        height=100,
        placeholder="What matters most? Cost, delivery, quality, compliance?",
    )
    budget = st.text_input(
        "Budget / cost expectation",
        value=rfq_fields.get("budget", ""),
        placeholder="Optional budget guidance."
    )

    save_rfq = st.form_submit_button("Save RFQ details")

if save_rfq:
    st.session_state.rfq_fields = {
        "title": title,
        "general_info": general_info,
        "scope_of_work": scope_of_work,
        "line_items": line_items,
        "timeline": timeline,
        "compliance_requirements": compliance_requirements,
        "evaluation_criteria": evaluation_criteria,
        "budget": budget,
    }
    st.success("RFQ details saved.")

if st.session_state.rfq_fields.get("title"):
    st.markdown("### Current RFQ details")
    st.write(st.session_state.rfq_fields)

if st.button("Generate vendor questionnaire"):
    if st.session_state.rfq_fields.get("scope_of_work") or st.session_state.rfq_fields.get("general_info"):
        st.session_state.generated_questionnaire = generate_questionnaire(st.session_state.rfq_fields)
        st.success("Vendor questionnaire generated.")
    else:
        st.warning("Please save RFQ details before generating the questionnaire.")

if st.session_state.generated_questionnaire:
    st.markdown("### Generated vendor questionnaire")
    for index, question in enumerate(st.session_state.generated_questionnaire, start=1):
        st.write(f"**Q{index}.** {question}")
