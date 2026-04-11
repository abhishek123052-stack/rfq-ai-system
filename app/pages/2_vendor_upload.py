import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import streamlit as st
from app.components.utils import initialize_session_state, parse_uploaded_files

initialize_session_state()

st.title("2. Vendor Response Upload")
st.markdown(
    "Upload one response document per vendor. The system accepts messy vendor files and preserves them for extraction."
)

st.info(
    "Upload vendor responses in any supported format: txt, csv, pdf, docx, xlsx, pptx."
)

uploaded_files = st.file_uploader(
    "Upload vendor documents",
    type=["txt", "csv", "pdf", "docx", "xlsx", "pptx"],
    accept_multiple_files=True,
)

if uploaded_files:
    st.session_state.uploaded_docs = [file.name for file in uploaded_files]
    st.session_state.parsed_documents = parse_uploaded_files(uploaded_files)
    st.success(f"{len(uploaded_files)} document(s) uploaded.")

if st.session_state.parsed_documents:
    st.markdown("### Uploaded vendor documents")
    for doc in st.session_state.parsed_documents:
        with st.expander(doc["name"]):
            st.write(f"Type: {doc['type']}")
            if doc["is_binary"]:
                st.warning("Binary or unsupported document preview. The document is stored for extraction.")
            else:
                st.text_area(
                    "Document preview",
                    value=doc["content"][:2000],
                    height=180,
                )
