import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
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
    "This prototype demonstrates a browser-ready RFQ workflow with input, document upload, extraction, analysis, and recommendation."  
)

with st.sidebar:
    st.header("Quick start")
    st.markdown(
        "1. Open **RFQ Input** page\n"
        "2. Add a short RFQ description\n"
        "3. Upload vendor / contract documents\n"
        "4. Review extraction, analysis, and recommendation"
    )
    st.divider()
    if st.button("Reset workspace"):
        for key in [
            "rfq_text",
            "uploaded_docs",
            "parsed_documents",
            "extraction_result",
            "analysis_result",
            "recommendation_result",
        ]:
            st.session_state[key] = [] if isinstance(st.session_state.get(key), list) else ""
        st.experimental_rerun()

st.markdown("---")

st.subheader("Workspace status")
col1, col2, col3 = st.columns(3)
col1.metric("RFQ text", "Saved" if st.session_state.rfq_text else "Missing")
col2.metric("Documents", len(st.session_state.uploaded_docs))
col3.metric(
    "Extraction",
    "Ready" if st.session_state.extraction_result else "Pending",
)

st.info(
    "Use the page menu at the top to move through the workflow: RFQ Input → Document Upload → Extraction → Analysis → Recommendation."
)
