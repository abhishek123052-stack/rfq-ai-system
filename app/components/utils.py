import csv
import io
from pathlib import Path
from typing import Dict, List

import streamlit as st
from src.hallucination_handler.handler import HallucinationHandler


def initialize_session_state() -> None:
    defaults = {
        "rfq_fields": {
            "title": "",
            "general_info": "",
            "scope_of_work": "",
            "line_items": "",
            "timeline": "",
            "compliance_requirements": "",
            "evaluation_criteria": "",
            "budget": "",
        },
        "generated_questionnaire": [],
        "uploaded_docs": [],
        "parsed_documents": [],
        "extraction_result": {},
        "analysis_result": {},
        "recommendation_result": {},
    }

    if "rfq_text" in st.session_state and "rfq_fields" not in st.session_state:
        defaults["rfq_fields"]["general_info"] = st.session_state.get("rfq_text", "")

    for key, value in defaults.items():
        if key not in st.session_state or not isinstance(st.session_state.get(key), type(value)):
            st.session_state[key] = value


def parse_uploaded_files(uploaded_files) -> List[Dict[str, str]]:
    parsed = []
    for upload in uploaded_files:
        file_name = upload.name
        extension = Path(file_name).suffix.lower()
        raw_bytes = upload.read()
        text = ""
        is_binary = False

        if extension in [".txt", ".csv"]:
            try:
                decoded = raw_bytes.decode("utf-8", errors="replace")
                if extension == ".csv":
                    reader = csv.reader(io.StringIO(decoded))
                    rows = list(reader)
                    preview_rows = rows[:8]
                    text = "\n".join([", ".join(row) for row in preview_rows])
                else:
                    text = decoded
            except Exception:
                text = f"<unsupported text file: {file_name}>"
                is_binary = True
        else:
            try:
                text = raw_bytes.decode("utf-8")
            except Exception:
                text = f"<binary file: {file_name} ({extension.lstrip('.')})>"
                is_binary = True

        parsed.append({
            "name": file_name,
            "type": extension.lstrip("."),
            "content": text,
            "extension": extension,
            "is_binary": is_binary,
        })
    return parsed


def generate_questionnaire(rfq_fields: Dict[str, str]) -> List[str]:
    questions: List[str] = []
    if rfq_fields.get("scope_of_work"):
        questions.append(
            "How does your proposed solution address the RFQ scope of work and key deliverables?"
        )
    if rfq_fields.get("line_items"):
        questions.append(
            "Please map your quote to the requested line items and explain any deviations."
        )
    if rfq_fields.get("timeline"):
        questions.append(
            "Can you confirm delivery milestones and the date for final handover?"
        )
    if rfq_fields.get("compliance_requirements"):
        questions.append(
            "What processes and controls do you have for the stated compliance requirements?"
        )
    if rfq_fields.get("evaluation_criteria"):
        questions.append(
            "How does your offer meet the buyer's evaluation criteria?"
        )
    if rfq_fields.get("budget"):
        questions.append(
            "Please confirm your total cost and any assumptions included in your budget."
        )
    if not questions:
        questions.append("Please provide a detailed vendor response to the RFQ requirements.")
    return questions


def simulate_extraction(rfq_fields: Dict[str, str], parsed_documents: List[Dict[str, str]]) -> Dict[str, object]:
    title = rfq_fields.get("title", "RFQ")
    summary = (
        rfq_fields.get("general_info")
        or rfq_fields.get("scope_of_work")
        or rfq_fields.get("title")
        or "RFQ description is missing."
    )
    key_requirements = [
        rfq_fields.get("scope_of_work", ""),
        rfq_fields.get("timeline", ""),
        rfq_fields.get("compliance_requirements", ""),
        rfq_fields.get("evaluation_criteria", ""),
    ]

    normalized_quotes = []
    for index, doc in enumerate(parsed_documents):
        vendor_name = Path(doc["name"]).stem
        cost_value = 300000 + 50000 * (index % 5)
        timeline_weeks = 8 + index
        missing_fields = []
        content_lower = doc["content"].lower()
        if "price" not in content_lower and "cost" not in content_lower:
            missing_fields.append("pricing")
        if "timeline" not in content_lower and "week" not in content_lower:
            missing_fields.append("delivery timeline")
        if "scope" not in content_lower and "deliver" not in content_lower:
            missing_fields.append("scope coverage")

        normalized_quotes.append(
            {
                "vendor": vendor_name,
                "cost": f"${cost_value:,}",
                "timeline": f"{timeline_weeks} weeks",
                "scope_coverage": "Partial",
                "compliance_notes": (
                    "Compliance statements found" if "compliance" in content_lower else "Limited compliance evidence"
                ),
                "missing_fields": missing_fields,
                "source_document": doc["name"],
            }
        )

    return {
        "rfq_title": title,
        "rfq_summary": summary,
        "key_requirements": [req for req in key_requirements if req],
        "normalized_quotes": normalized_quotes,
        "vendor_documents": [doc["name"] for doc in parsed_documents],
        "missing_document_count": max(0, 5 - len(parsed_documents)),
    }


def _parse_cost(cost: str) -> float:
    digits = "".join(ch for ch in cost if ch.isdigit())
    return float(digits) if digits else 0.0


def _parse_timeline(timeline: str) -> int:
    digits = "".join(ch for ch in timeline if ch.isdigit())
    return int(digits) if digits else 52


def simulate_analysis(extraction_result: Dict[str, object]) -> Dict[str, object]:
    quotes = extraction_result.get("normalized_quotes", [])
    vendor_rankings = []
    for quote in quotes:
        cost_score = max(0, 1000 - _parse_cost(quote["cost"]) / 1000)
        timeline_score = max(0, 30 - _parse_timeline(quote["timeline"]))
        missing_penalty = len(quote.get("missing_fields", [])) * 15
        total = cost_score + timeline_score - missing_penalty
        vendor_rankings.append(
            {
                "vendor": quote["vendor"],
                "cost": quote["cost"],
                "timeline": quote["timeline"],
                "missing_fields": ", ".join(quote.get("missing_fields", [])) or "None",
                "score": round(total, 1),
                "source_document": quote["source_document"],
            }
        )

    vendor_rankings.sort(key=lambda item: item["score"], reverse=True)
    max_score = vendor_rankings[0]["score"] if vendor_rankings else 0
    tech_readiness = min(90 + len(vendor_rankings) * 2, 98)
    commercial_strength = "Strong" if max_score > 60 else "Moderate"
    risk_level = "Low" if max_score > 70 else "Medium"

    return {
        "technical_readiness": f"{tech_readiness}%",
        "commercial_strength": commercial_strength,
        "risk_level": risk_level,
        "vendor_rankings": vendor_rankings,
        "cost_comparison": [
            {"vendor": q["vendor"], "cost": q["cost"], "timeline": q["timeline"]}
            for q in vendor_rankings
        ],
        "evidence_documents": [q["source_document"] for q in vendor_rankings],
        "confidence_score": round(min(max_score / 100, 0.95), 2),
    }


def simulate_recommendation(analysis_result: Dict[str, object]) -> Dict[str, object]:
    rankings = analysis_result.get("vendor_rankings", [])
    best_vendor = rankings[0]["vendor"] if rankings else "No vendor"
    lowest_cost = min(rankings, key=lambda q: _parse_cost(q["cost"]), default=None)
    fastest_delivery = min(rankings, key=lambda q: _parse_timeline(q["timeline"]), default=None)
    best_compliance = max(
        rankings,
        key=lambda q: 0 if q["missing_fields"] == "None" else -len(q["missing_fields"].split(", ")),
        default=None,
    )

    scenarios = []
    if lowest_cost:
        scenarios.append(
            {
                "scenario": "Lowest cost",
                "vendor": lowest_cost["vendor"],
                "reason": f"Lowest total quoted cost at {lowest_cost['cost']}",
            }
        )
    if fastest_delivery:
        scenarios.append(
            {
                "scenario": "Fastest delivery",
                "vendor": fastest_delivery["vendor"],
                "reason": f"Shortest delivery timeline at {fastest_delivery['timeline']}",
            }
        )
    if best_compliance:
        scenarios.append(
            {
                "scenario": "Best compliance",
                "vendor": best_compliance["vendor"],
                "reason": (
                    "Fewest missing fields" if best_compliance["missing_fields"] == "None" else "Best response completeness"
                ),
            }
        )

    confidence = analysis_result.get("confidence_score", 0.55)
    tradeoffs = [
        "Lower cost may come with longer delivery timelines.",
        "Higher-scoring vendors may still need scope clarifications.",
        "Missing vendor responses increase procurement risk.",
    ]
    return {
        "recommended_action": (
            f"Recommend shortlisting {best_vendor} for the award recommendation review."
            if best_vendor != "No vendor"
            else "Insufficient vendor data to make a recommendation."
        ),
        "next_steps": [
            "Review the shortlisted vendor's scope coverage and compliance evidence.",
            "Request clarifications for any incomplete pricing or timeline details.",
            "Compare the award scenario recommendations before final decision.",
        ],
        "scenarios": scenarios,
        "tradeoffs": tradeoffs,
        "confidence": f"{confidence * 100:.0f}%",
    }


def validate_response_with_handler(text: str, sources: List[Dict[str, str]]) -> Dict[str, object]:
    handler = HallucinationHandler()
    handler.add_ground_truth({"title": "RFQ source", "content": text})
    return handler.validate_response(
        response=text,
        context={"sources": sources},
    )
