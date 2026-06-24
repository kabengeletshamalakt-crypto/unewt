"""Algorithmes de similarité pour le moteur de recommandation telecom."""

from algorithms.euclidean import euclidean_distance
from algorithms.manhattan import manhattan_distance
from algorithms.cosine import cosine_similarity
from algorithms.knn import KNNRecommender
from algorithms.weighted_score import weighted_score
from algorithms.recommendation_engine import RecommendationEngine

__all__ = [
    "euclidean_distance",
    "manhattan_distance",
    "cosine_similarity",
    "KNNRecommender",
    "weighted_score",
    "RecommendationEngine",
]
