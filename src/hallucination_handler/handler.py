"""
Hallucination Handler Module

Manages LLM hallucinations through validation, grounding, and confidence scoring.
"""

from typing import Dict, Any, List
import re

class HallucinationHandler:
    def __init__(self):
        self.ground_truth_sources = []
        self.validation_rules = []

    def add_ground_truth(self, source: Dict[str, Any]):
        """Add a source of ground truth for validation."""
        self.ground_truth_sources.append(source)

    def validate_response(self, response: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """Validate LLM response against ground truth and rules."""
        validation_result = {
            "is_hallucinated": False,
            "confidence_score": 0.0,
            "issues": [],
            "sources_attributed": []
        }

        # Check factual claims
        claims = self.extract_claims(response)
        for claim in claims:
            if not self.verify_claim(claim, self.ground_truth_sources):
                validation_result["issues"].append(f"Unverified claim: {claim}")
                validation_result["is_hallucinated"] = True

        # Confidence scoring based on source attribution
        if "sources" in context:
            validation_result["sources_attributed"] = context["sources"]
            validation_result["confidence_score"] = len(context["sources"]) / max(len(claims), 1)

        # Apply custom validation rules
        for rule in self.validation_rules:
            if not rule(response):
                validation_result["issues"].append("Failed custom validation rule")

        return validation_result

    def extract_claims(self, text: str) -> List[str]:
        """Extract factual claims from text."""
        # Simple extraction: sentences with numbers or specific terms
        sentences = re.split(r'[.!?]', text)
        claims = []
        for sent in sentences:
            if re.search(r'\d+|\$|percent|company|product', sent, re.IGNORECASE):
                claims.append(sent.strip())
        return claims

    def verify_claim(self, claim: str, sources: List[Dict]) -> bool:
        """Verify a claim against sources."""
        # Placeholder: in real implementation, use semantic search or fact-checking
        for source in sources:
            if claim.lower() in source.get("content", "").lower():
                return True
        return False

    def add_validation_rule(self, rule_func):
        """Add a custom validation rule."""
        self.validation_rules.append(rule_func)

    def ground_response(self, response: str, sources: List[Dict]) -> str:
        """Ground the response with source citations."""
        grounded = response + "\n\nSources:\n"
        for i, source in enumerate(sources, 1):
            grounded += f"{i}. {source.get('title', 'Source')}\n"
        return grounded