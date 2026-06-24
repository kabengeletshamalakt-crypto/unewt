"""Tests pour la distance de Manhattan."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

from algorithms.manhattan import manhattan_distance


class TestManhattanDistance:
    def test_manhattan_identical(self, sample_user_vector):
        """Distance = 0 pour vecteurs identiques."""
        result = manhattan_distance(sample_user_vector, [sample_user_vector])
        assert len(result) == 1
        assert result[0] == 0.0

    def test_manhattan_simple(self):
        """|0-3|+|0-4|+|0-0| = 7."""
        result = manhattan_distance([0.0, 0.0, 0.0], [[3.0, 4.0, 0.0]], normalize=False)
        assert result[0] == 7.0

    def test_manhattan_multiple(self, sample_user_vector, sample_bundle_vectors):
        """Retourne le bon nombre de résultats."""
        result = manhattan_distance(sample_user_vector, sample_bundle_vectors)
        assert len(result) == len(sample_bundle_vectors)
