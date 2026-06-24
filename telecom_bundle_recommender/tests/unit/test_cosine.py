"""Tests pour la similarité cosinus."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

from algorithms.cosine import cosine_similarity


class TestCosineSimilarity:
    def test_cosine_identical(self, sample_user_vector):
        """Similarité = 1.0 pour vecteurs identiques."""
        result = cosine_similarity(sample_user_vector, [sample_user_vector])
        assert len(result) == 1
        assert abs(result[0] - 1.0) < 1e-6

    def test_cosine_orthogonal(self):
        """Similarité = 0.0 pour vecteurs perpendiculaires."""
        result = cosine_similarity([1.0, 0.0, 0.0], [[0.0, 1.0, 0.0]])
        assert abs(result[0] - 0.0) < 1e-6

    def test_cosine_range(self, sample_user_vector, sample_bundle_vectors):
        """Résultats entre 0 et 1."""
        result = cosine_similarity(sample_user_vector, sample_bundle_vectors)
        for sim in result:
            assert 0.0 <= sim <= 1.0, f"Similarité hors range: {sim}"

    def test_cosine_multiple(self, sample_user_vector, sample_bundle_vectors):
        """Retourne le bon nombre de résultats."""
        result = cosine_similarity(sample_user_vector, sample_bundle_vectors)
        assert len(result) == len(sample_bundle_vectors)
