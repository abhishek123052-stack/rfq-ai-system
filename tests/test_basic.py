"""
Basic tests for RFQ AI System components.
"""

import pytest
from src.vendor_resolution.resolver import VendorResolver
from src.recommender.system import RecommenderSystem
import pandas as pd

def test_vendor_resolver():
    resolver = VendorResolver()
    resolver.add_vendor({"name": "ABC Corp"})
    resolver.add_vendor({"name": "ABC Corporation"})

    duplicates = resolver.find_duplicates(threshold=0.5)
    assert len(duplicates) > 0

def test_recommender():
    recommender = RecommenderSystem()
    # Sample data
    data = {
        'user_id': [1, 1, 2, 2],
        'item_id': [1, 2, 1, 3],
        'rating': [5, 3, 4, 2]
    }
    df = pd.DataFrame(data)
    recommender.fit(df)

    recs = recommender.recommend(1)
    assert isinstance(recs, list)