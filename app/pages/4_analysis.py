import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import streamlit as st
from app.components.utils import initialize_session_state, simulate_analysis

initialize_session_state()

st.title("4. Analysis")
st.markdown(
    "Review the technical and commercial analysis generated from the extracted RFQ details."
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
    st.json(st.session_state.analysis_result)
    col1, col2, col3 = st.columns(3)
    col1.metric("Technical readiness", st.session_state.analysis_result["technical_readiness"])
    col2.metric("Commercial strength", st.session_state.analysis_result["commercial_strength"])
    col3.metric("Risk level", st.session_state.analysis_result["risk_level"])
