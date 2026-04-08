import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import streamlit as st
from app.components.utils import initialize_session_state

initialize_session_state()

st.title("1. RFQ Input")
st.markdown("Enter the RFQ description or upload a short summary of the opportunity.")

rfq_text = st.text_area(
    "RFQ description",
    value=st.session_state.rfq_text,
    height=240,
    placeholder="Describe the RFQ scope, timeline, and evaluation criteria...",
)

if st.button("Save RFQ description"):
    st.session_state.rfq_text = rfq_text
    st.success("RFQ description saved.")

if st.session_state.rfq_text:
    st.markdown("### Current RFQ description")
    st.write(st.session_state.rfq_text)
