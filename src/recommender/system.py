"""
Recommendation System Module

Provides recommendations for suppliers or products in RFQ process.
Uses collaborative filtering approach.
"""

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

class RecommenderSystem:
    def __init__(self):
        self.user_item_matrix = None
        self.item_similarity = None

    def fit(self, interactions_df):
        """Train the recommender on interaction data."""
        # Create user-item matrix
        self.user_item_matrix = interactions_df.pivot_table(
            index='user_id', columns='item_id', values='rating', fill_value=0
        )

        # Compute item similarity
        self.item_similarity = cosine_similarity(self.user_item_matrix.T)
        self.item_similarity = pd.DataFrame(
            self.item_similarity,
            index=self.user_item_matrix.columns,
            columns=self.user_item_matrix.columns
        )

    def recommend(self, user_id, top_n=5):
        """Recommend items for a user."""
        if self.user_item_matrix is None:
            raise ValueError("Model not trained. Call fit() first.")

        if user_id not in self.user_item_matrix.index:
            return []  # New user, no recommendations

        user_ratings = self.user_item_matrix.loc[user_id]
        similar_items = self.item_similarity.dot(user_ratings).div(
            self.item_similarity.sum(axis=1) + 1e-8  # Avoid division by zero
        )

        # Exclude already rated items
        similar_items = similar_items[user_ratings == 0]

        return similar_items.nlargest(top_n).index.tolist()

    def debug_recommendations(self, user_id):
        """Debug why certain recommendations are made."""
        if self.user_item_matrix is None:
            return "Model not trained"

        user_ratings = self.user_item_matrix.loc[user_id]
        rated_items = user_ratings[user_ratings > 0].index.tolist()

        return {
            "rated_items": rated_items,
            "user_profile": user_ratings.to_dict()
        }