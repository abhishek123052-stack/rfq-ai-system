"""
Vendor Identity Resolution Module

Handles entity resolution and deduplication of vendor data.
Uses a combination of rule-based and ML approaches.
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

class VendorResolver:
    def __init__(self):
        self.vectorizer = TfidfVectorizer()
        self.vendors = []

    def preprocess_name(self, name):
        """Clean and normalize vendor names."""
        if not name:
            return ""
        # Remove special chars, lowercase
        name = re.sub(r'[^\w\s]', '', str(name)).lower()
        return name.strip()

    def add_vendor(self, vendor_data):
        """Add a vendor to the database."""
        processed_name = self.preprocess_name(vendor_data.get('name', ''))
        vendor_data['processed_name'] = processed_name
        self.vendors.append(vendor_data)

    def find_duplicates(self, threshold=0.8):
        """Find potential duplicate vendors using cosine similarity."""
        if len(self.vendors) < 2:
            return []

        names = [v['processed_name'] for v in self.vendors]
        tfidf_matrix = self.vectorizer.fit_transform(names)
        similarities = cosine_similarity(tfidf_matrix)

        duplicates = []
        for i in range(len(similarities)):
            for j in range(i+1, len(similarities)):
                if similarities[i][j] > threshold:
                    duplicates.append((self.vendors[i], self.vendors[j], similarities[i][j]))

        return duplicates

    def resolve_entity(self, new_vendor):
        """Resolve if new vendor matches existing ones."""
        processed = self.preprocess_name(new_vendor.get('name', ''))
        # Simple rule-based check first
        for vendor in self.vendors:
            if processed == vendor['processed_name']:
                return vendor  # Exact match

        # Then ML-based similarity
        duplicates = self.find_duplicates()
        for dup in duplicates:
            if dup[0]['processed_name'] == processed or dup[1]['processed_name'] == processed:
                return dup[0]  # Return first match

        return None  # No match