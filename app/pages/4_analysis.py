import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import streamlit as st
from app.components.utils import initialize_session_state, simulate_analysis

initialize_session_state()

st.title("4. Technical & Commercial Analysis")
st.markdown(
    "Review live analysis of vendor responses and compare cost, delivery, and completeness."
)

if not st.session_state.extraction_result:
    st.warning("Run extraction first to generate analysis.")
else:
    if st.button("Run analysis"):
        analysis_result = simulate_analysis(st.session_state.extraction_result)
        st.session_state.analysis_result = analysis_result
        st.success("Analysis complete.")

if st.session_state.analysis_result:
    st.markdown("### Analysis summary")
    st.metric("Technical readiness", st.session_state.analysis_result["technical_readiness"])
    st.metric("Commercial strength", st.session_state.analysis_result["commercial_strength"])
    st.metric("Risk level", st.session_state.analysis_result["risk_level"])

    if st.session_state.analysis_result.get("cost_comparison"):
        st.markdown("### Cost comparison")
        st.table(st.session_state.analysis_result["cost_comparison"])

    if st.session_state.analysis_result.get("vendor_rankings"):
        st.markdown("### Vendor rankings")
        st.table(st.session_state.analysis_result["vendor_rankings"])

    if st.session_state.analysis_result.get("evidence_documents"):
        st.markdown("### Evidence from documents")
        st.write(st.session_state.analysis_result["evidence_documents"])
