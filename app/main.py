import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import streamlit as st
from app.components.utils import initialize_session_state

st.set_page_config(
    page_title="RFQ AI System Prototype",
    page_icon="🚀",
    layout="wide",
)

initialize_session_state()

st.title("RFQ AI System Prototype")
st.markdown(
    "This prototype demonstrates an RFQ-driven workflow that generates vendor questionnaires, ingests messy vendor responses, normalizes quotations, and recommends award decisions."
)

with st.sidebar:
    st.header("Quick start")
    st.markdown(
        "1. Open **RFQ Input** page\n"
        "2. Enter RFQ details and generate vendor questionnaire\n"
        "3. Upload vendor response documents\n"
        "4. Run extraction and normalization\n"
        "5. Review analysis and award recommendation"
    )
    st.divider()
    if st.button("Reset workspace"):
        keys = [
            "rfq_fields",
            "generated_questionnaire",
            "uploaded_docs",
            "parsed_documents",
            "extraction_result",
            "analysis_result",
            "recommendation_result",
        ]
        for key in keys:
            if key == "rfq_fields":
                st.session_state[key] = {
                    "title": "",
                    "general_info": "",
                    "scope_of_work": "",
                    "line_items": "",
                    "timeline": "",
                    "compliance_requirements": "",
                    "evaluation_criteria": "",
                    "budget": "",
                }
            else:
                st.session_state[key] = [] if isinstance(st.session_state.get(key), list) else {}
        st.experimental_rerun()

st.markdown("---")

st.subheader("Workspace status")
col1, col2, col3 = st.columns(3)
rfq_fields = st.session_state.get("rfq_fields", {})
col1.metric("RFQ saved", "Yes" if rfq_fields.get("title") else "No")
col2.metric("Documents", len(st.session_state.uploaded_docs))
col3.metric(
    "Extraction",
    "Ready" if st.session_state.extraction_result else "Pending",
)

st.info(
    "Use the page menu at the top to move through the workflow: RFQ Input → Vendor Upload → Extraction → Analysis → Recommendation."
)
