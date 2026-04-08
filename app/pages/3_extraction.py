import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import streamlit as st
from app.components.utils import initialize_session_state, simulate_extraction, validate_response_with_handler

initialize_session_state()

st.title("3. Extraction")
st.markdown(
    "Run the extraction stage to produce a structured RFQ summary, capture key requirements, and flag risks."
)

if not st.session_state.rfq_text and not st.session_state.parsed_documents:
    st.warning("Please add RFQ text and upload documents before running extraction.")
else:
    if st.button("Run extraction"):
        extraction_result = simulate_extraction(
            st.session_state.rfq_text,
            st.session_state.parsed_documents,
        )
        st.session_state.extraction_result = extraction_result
        validation = validate_response_with_handler(
            text=extraction_result["rfq_summary"],
            sources=st.session_state.parsed_documents,
        )
        st.session_state.extraction_result["validation"] = validation
        st.success("Extraction complete.")

if st.session_state.extraction_result:
    st.markdown("### Extracted structure")
    st.json(st.session_state.extraction_result)
    if st.session_state.extraction_result.get("validation"):
        st.markdown("### Hallucination validation")
        st.json(st.session_state.extraction_result["validation"])
