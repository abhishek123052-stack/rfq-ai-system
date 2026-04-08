"""
Base Agent Class and Specific Agents
"""

from abc import ABC, abstractmethod
from typing import Any, Dict

class BaseAgent(ABC):
    def __init__(self, name: str):
        self.name = name
        self.cost = 0  # Track API costs

    @abstractmethod
    def execute(self, task: str, **kwargs) -> Any:
        pass

    def get_status(self) -> Dict[str, Any]:
        return {"name": self.name, "status": "active", "cost": self.cost}

class VendorResolutionAgent(BaseAgent):
    def __init__(self):
        super().__init__("VendorResolutionAgent")
        from ..vendor_resolution.resolver import VendorResolver
        self.resolver = VendorResolver()

    def execute(self, task: str, **kwargs) -> Any:
        if task == "resolve_vendor":
            vendor_data = kwargs.get("vendor_data")
            return self.resolver.resolve_entity(vendor_data)
        return {"error": "Unknown task"}

class RecommendationAgent(BaseAgent):
    def __init__(self):
        super().__init__("RecommendationAgent")
        from ..recommender.system import RecommenderSystem
        self.recommender = RecommenderSystem()

    def execute(self, task: str, **kwargs) -> Any:
        if task == "get_recommendations":
            user_id = kwargs.get("user_id")
            return self.recommender.recommend(user_id)
        return {"error": "Unknown task"}

class ContractExtractionAgent(BaseAgent):
    def __init__(self):
        super().__init__("ContractExtractionAgent")
        from ..contract_extraction.extractor import ClauseExtractor
        self.extractor = ClauseExtractor()

    def execute(self, task: str, **kwargs) -> Any:
        if task == "extract_clauses":
            document_text = kwargs.get("document_text")
            return self.extractor.extract_clauses(document_text)
        return {"error": "Unknown task"}

class HallucinationCheckAgent(BaseAgent):
    def __init__(self):
        super().__init__("HallucinationCheckAgent")
        from ..hallucination_handler.handler import HallucinationHandler
        self.handler = HallucinationHandler()

    def execute(self, task: str, **kwargs) -> Any:
        if task == "validate_response":
            response = kwargs.get("response")
            context = kwargs.get("context", {})
            return self.handler.validate_response(response, context)
        return {"error": "Unknown task"}