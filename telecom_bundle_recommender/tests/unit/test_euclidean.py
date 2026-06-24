"""Tests pour la distance euclidienne."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

from algorithms.euclidean import euclidean_distance


class TestEuclideanDistance:
    def test_euclidean_identical(self, sample_user_vector):
        """Distance = 0 pour vecteurs identiques."""
        result = euclidean_distance(sample_user_vector, [sample_user_vector])
        assert len(result) == 1
        assert result[0] == 0.0

    def test_euclidean_simple(self):
        """Distance entre [0,0,0] et [3,4,0] = 5.0."""
        result = euclidean_distance([0.0, 0.0, 0.0], [[3.0, 4.0, 0.0]], normalize=False)
        assert result[0] == 5.0

    def test_euclidean_normalize(self, sample_user_vector, sample_bundle_vectors):
        """Vérifie que la normalisation change le résultat."""
        result_with_norm = euclidean_distance(sample_user_vector, sample_bundle_vectors, normalize=True)
        result_without_norm = euclidean_distance(sample_user_vector, sample_bundle_vectors, normalize=False)
        # Les résultats doivent être différents
        assert result_with_norm != result_without_norm

    def test_euclidean_multiple(self, sample_user_vector, sample_bundle_vectors):
        """Retourne le bon nombre de résultats."""
        result = euclidean_distance(sample_user_vector, sample_bundle_vectors)
        assert len(result) == len(sample_bundle_vectors)

    def test_euclidean_order(self, sample_user_vector, sample_bundle_vectors):
        """Vérifie l'ordre des résultats - le bundle identique devrait avoir distance 0."""
        result = euclidean_distance(sample_user_vector, sample_bundle_vectors, normalize=False)
        # Le 3ème bundle est identique à l'utilisateur
        assert result[2] == 0.0
        # Toutes les distances doivent être >= 0
        assert all(d >= 0 for d in result)
