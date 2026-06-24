"""Tests pour le recommandeur KNN."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

from algorithms.knn import KNNRecommender


class TestKNNRecommender:
    def test_knn_fit(self, sample_bundle_vectors):
        """Le modèle s'entraîne correctement."""
        knn = KNNRecommender(k=3)
        knn.fit(sample_bundle_vectors)
        assert knn.is_fitted is True

    def test_knn_recommend(self, sample_user_vector, sample_bundle_vectors):
        """Retourne k résultats."""
        knn = KNNRecommender(k=3)
        knn.fit(sample_bundle_vectors)
        indices, distances = knn.recommend(sample_user_vector)
        assert len(indices) == 3
        assert len(distances) == 3

    def test_knn_different_metrics(self, sample_user_vector, sample_bundle_vectors):
        """Test avec euclidean et manhattan."""
        for metric in ["euclidean", "manhattan"]:
            knn = KNNRecommender(k=3, metric=metric)
            knn.fit(sample_bundle_vectors)
            indices, distances = knn.recommend(sample_user_vector)
            assert len(indices) == 3
            assert all(d >= 0 for d in distances)

    def test_knn_k_parameter(self, sample_user_vector, sample_bundle_vectors):
        """Test avec k=1 et k=3."""
        for k in [1, 3]:
            knn = KNNRecommender(k=k)
            knn.fit(sample_bundle_vectors)
            indices, distances = knn.recommend(sample_user_vector)
            assert len(indices) == k
            assert len(distances) == k

    def test_knn_is_fitted(self, sample_bundle_vectors):
        """is_fitted après fit."""
        knn = KNNRecommender(k=3)
        assert knn.is_fitted is False
        knn.fit(sample_bundle_vectors)
        assert knn.is_fitted is True
