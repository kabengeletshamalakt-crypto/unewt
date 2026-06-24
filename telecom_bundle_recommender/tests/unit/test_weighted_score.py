"""Tests pour le score pondéré."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

import pytest
from algorithms.weighted_score import weighted_score


class TestWeightedScore:
    def test_weighted_identical(self, sample_user_vector):
        """Score = 100 pour identique."""
        result = weighted_score(sample_user_vector, [sample_user_vector])
        assert len(result) == 1
        assert result[0] == 100.0

    def test_weighted_default_weights(self, sample_user_vector, sample_bundle_vectors):
        """Utilise les poids par défaut."""
        result = weighted_score(sample_user_vector, sample_bundle_vectors)
        assert len(result) == len(sample_bundle_vectors)
        # Avec les poids par défaut, le bundle identique doit avoir 100
        assert result[2] == 100.0  # 3ème bundle est identique

    def test_weighted_custom_weights(self, sample_user_vector, sample_bundle_vectors):
        """Poids personnalisés."""
        custom_weights = {"voice": 0.5, "sms": 0.3, "data": 0.2}
        result = weighted_score(sample_user_vector, sample_bundle_vectors, weights=custom_weights)
        assert len(result) == len(sample_bundle_vectors)
        # Les scores doivent être différents des poids par défaut
        default_result = weighted_score(sample_user_vector, sample_bundle_vectors)
        assert result != default_result

    def test_weighted_invalid_weights(self, sample_user_vector, sample_bundle_vectors):
        """Lève ValueError si somme != 1.0."""
        invalid_weights = {"voice": 0.5, "sms": 0.5, "data": 0.5}  # somme = 1.5
        with pytest.raises(ValueError):
            weighted_score(sample_user_vector, sample_bundle_vectors, weights=invalid_weights)

    def test_weighted_range(self, sample_user_vector, sample_bundle_vectors):
        """Score entre 0 et 100."""
        result = weighted_score(sample_user_vector, sample_bundle_vectors)
        for score in result:
            assert 0.0 <= score <= 100.0, f"Score hors range: {score}"
