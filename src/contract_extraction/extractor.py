"""
Contract Clause Extraction Module

Extracts specific clauses from contract documents using NLP.
Focuses on high precision for legal documents.
"""

import re
import spacy
from typing import List, Dict

class ClauseExtractor:
    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")  # Load spaCy model
        self.clause_patterns = {
            "termination": r"termination|terminate|end of agreement",
            "payment": r"payment|pay|fee|compensation",
            "liability": r"liability|liable|responsibility",
            "confidentiality": r"confidential|non-disclosure|secret",
        }

    def preprocess_text(self, text: str) -> str:
        """Clean and preprocess contract text."""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    def extract_clauses(self, document_text: str) -> Dict[str, List[str]]:
        """Extract clauses by type from document."""
        text = self.preprocess_text(document_text)
        doc = self.nlp(text)

        clauses = {clause_type: [] for clause_type in self.clause_patterns}

        # Split into sentences
        sentences = [sent.text.strip() for sent in doc.sents]

        for sentence in sentences:
            for clause_type, pattern in self.clause_patterns.items():
                if re.search(pattern, sentence, re.IGNORECASE):
                    clauses[clause_type].append(sentence)

        return clauses

    def extract_from_pdf(self, pdf_path: str) -> Dict[str, List[str]]:
        """Extract clauses from PDF (placeholder for OCR integration)."""
        # In real implementation, use PyPDF2 or pdfplumber for text extraction
        # For now, assume text is provided
        raise NotImplementedError("PDF extraction requires additional libraries")

    def validate_extraction(self, extracted_clauses: Dict[str, List[str]]) -> Dict[str, float]:
        """Validate extraction quality (precision-focused)."""
        # Placeholder for validation metrics
        validation_scores = {}
        for clause_type, clauses in extracted_clauses.items():
            # Simple heuristic: longer clauses might be more relevant
            avg_length = sum(len(c) for c in clauses) / len(clauses) if clauses else 0
            validation_scores[clause_type] = min(avg_length / 100, 1.0)  # Normalize

        return validation_scores