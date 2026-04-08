import streamlit as st
from typing import List, Dict
from src.hallucination_handler.handler import HallucinationHandler


def initialize_session_state() -> None:
    defaults = {
        "rfq_text": "",
        "uploaded_docs": [],
        "parsed_documents": [],
        "extraction_result": {},
        "analysis_result": {},
        "recommendation_result": {},
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def parse_uploaded_files(uploaded_files) -> List[Dict[str, str]]:
    parsed = []
    for upload in uploaded_files:
        content_bytes = upload.read()
        try:
            text = content_bytes.decode("utf-8")
        except Exception:
            text = f"<binary file: {upload.name} ({upload.type or 'unknown'})>"

        parsed.append({
            "name": upload.name,
            "type": upload.type or "unknown",
            "content": text,
        })
    return parsed


def simulate_extraction(rfq_text: str, parsed_documents: List[Dict[str, str]]) -> Dict[str, object]:
    summary = rfq_text.strip()[:300] if rfq_text else "No RFQ description provided."
    vendor_names = [doc["name"] for doc in parsed_documents]
    extracted = {
        "rfq_summary": summary,
        "key_requirements": [
            "Complete technical compliance",
            "Competitive pricing",
            "Delivery timeline within 8 weeks",
        ],
        "vendor_documents": vendor_names,
        "cost_estimate": "$400k - $550k",
        "risk_flags": ["Incomplete scope statement", "Limited performance guarantees"],
    }
    return extracted


def simulate_analysis(extraction_result: Dict[str, object]) -> Dict[str, object]:
    readiness_score = 70
    if extraction_result.get("rfq_summary"):
        readiness_score += min(len(extraction_result["rfq_summary"]) // 20, 20)
    if extraction_result.get("vendor_documents"):
        readiness_score += min(len(extraction_result["vendor_documents"]) * 5, 15)

    analysis = {
        "technical_readiness": f"{min(readiness_score, 95)}%",
        "commercial_strength": "Moderate",
        "risk_level": "Medium",
        "top_issues": [
            "Scope definitions are broad",
            "Vendor compliance evidence is limited",
        ],
        "confidence_score": round(min(readiness_score, 95) / 100, 2),
    }
    return analysis


def simulate_recommendation(analysis_result: Dict[str, object]) -> Dict[str, object]:
    confidence = analysis_result.get("confidence_score", 0.55)
    if confidence >= 0.75:
        recommendation = "Proceed with vendor evaluation and include a technical clarifications round."
    else:
        recommendation = "Request additional vendor documentation and refine the RFQ scope."

    return {
        "recommended_action": recommendation,
        "next_steps": [
            "Validate vendor compliance evidence.",
            "Add detailed timeline and milestone requirements.",
            "Run a final risk review before shortlisting.",
        ],
        "confidence": f"{confidence * 100:.0f}%",
    }


def validate_response_with_handler(text: str, sources: List[Dict[str, str]]) -> Dict[str, object]:
    handler = HallucinationHandler()
    handler.add_ground_truth({"title": "RFQ source", "content": text})
    return handler.validate_response(
        response=text,
        context={"sources": sources},
    )
