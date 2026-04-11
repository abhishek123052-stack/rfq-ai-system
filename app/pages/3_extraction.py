import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import streamlit as st
from app.components.utils import initialize_session_state, simulate_extraction, validate_response_with_handler

initialize_session_state()

st.title("3. Extraction & Normalization")
st.markdown(
    "Extract key RFQ requirements and normalize vendor quotations into a consistent structure."
)

rfq_fields = st.session_state.get("rfq_fields", {})
if not rfq_fields.get("title") or not st.session_state.parsed_documents:
    st.warning("Please save RFQ details and upload vendor documents before running extraction.")
else:
    if st.button("Run extraction"):
        extraction_result = simulate_extraction(
            rfq_fields,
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
    st.markdown("### Extracted RFQ summary")
    st.write(st.session_state.extraction_result.get("rfq_summary"))
    st.markdown("### Normalized requirements")
    st.json(st.session_state.extraction_result.get("key_requirements", []))

    if st.session_state.extraction_result.get("normalized_quotes"):
        st.markdown("### Normalized vendor quotations")
        st.table(st.session_state.extraction_result["normalized_quotes"])

    if st.session_state.extraction_result.get("validation"):
        st.markdown("### Hallucination validation")
        st.json(st.session_state.extraction_result["validation"])
