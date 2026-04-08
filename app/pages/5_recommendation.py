import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import streamlit as st
from app.components.utils import initialize_session_state, simulate_recommendation

initialize_session_state()

st.title("5. Recommendation")
st.markdown(
    "Generate a recommendation for next steps based on the RFQ extraction and analysis."
)

if not st.session_state.analysis_result:
    st.warning("Complete the analysis step first to generate recommendations.")
else:
    if st.button("Generate recommendation"):
        recommendation_result = simulate_recommendation(st.session_state.analysis_result)
        st.session_state.recommendation_result = recommendation_result
        st.success("Recommendation ready.")

if st.session_state.recommendation_result:
    st.markdown("### Recommendation")
    st.write(st.session_state.recommendation_result["recommended_action"])
    st.markdown("### Next steps")
    for step in st.session_state.recommendation_result["next_steps"]:
        st.write(f"- {step}")
    st.markdown(f"**Confidence**: {st.session_state.recommendation_result['confidence']}")
