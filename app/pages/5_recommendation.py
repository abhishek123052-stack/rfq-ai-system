import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import streamlit as st
from app.components.utils import initialize_session_state, simulate_recommendation

initialize_session_state()

st.title("5. Award Recommendation")
st.markdown(
    "Generate an award recommendation based on normalized vendor quotes, analysis, and scenario trade-offs."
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
    st.markdown("### Scenario recommendations")
    for scenario in st.session_state.recommendation_result.get("scenarios", []):
        st.write(f"- {scenario['scenario']}: {scenario['vendor']} ({scenario['reason']})")
    st.markdown("### Trade-offs")
    for tradeoff in st.session_state.recommendation_result.get("tradeoffs", []):
        st.write(f"- {tradeoff}")
    st.markdown(f"**Confidence**: {st.session_state.recommendation_result['confidence']}")
