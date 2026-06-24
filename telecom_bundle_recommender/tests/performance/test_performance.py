"""Tests de performance avec benchmark."""
import time
import numpy as np
import pytest

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))


class TestPerformance:
    def _generate_bundles(self, n: int):
        """Génère n bundles aléatoires."""
        from dataclasses import dataclass

        @dataclass
        class MockBundle:
            id: int
            name: str
            voice_minutes: int
            sms_count: int
            data_mb: float
            price: float

        bundles = []
        for i in range(n):
            bundles.append(MockBundle(
                id=i,
                name=f"Bundle {i}",
                voice_minutes=np.random.randint(0, 1000),
                sms_count=np.random.randint(0, 1000),
                data_mb=np.random.uniform(100, 102400),
                price=np.random.uniform(5, 50)
            ))
        return bundles

    def test_performance_100_bundles(self):
        """< 100ms pour 100 bundles."""
        bundles = self._generate_bundles(100)
        user_vector = [120.0, 75.0, 1536.0]

        from algorithms.euclidean import euclidean_distance
        bundle_vectors = [[b.voice_minutes, b.sms_count, b.data_mb] for b in bundles]

        start = time.time()
        result = euclidean_distance(user_vector, bundle_vectors)
        elapsed = time.time() - start

        assert len(result) == 100
        assert elapsed < 0.1, f"Trop lent: {elapsed:.3f}s"

    def test_performance_1000_bundles(self):
        """< 500ms pour 1000 bundles."""
        bundles = self._generate_bundles(1000)
        user_vector = [120.0, 75.0, 1536.0]

        from algorithms.euclidean import euclidean_distance
        bundle_vectors = [[b.voice_minutes, b.sms_count, b.data_mb] for b in bundles]

        start = time.time()
        result = euclidean_distance(user_vector, bundle_vectors)
        elapsed = time.time() - start

        assert len(result) == 1000
        assert elapsed < 0.5, f"Trop lent: {elapsed:.3f}s"

    def test_performance_10000_bundles(self):
        """< 2s pour 10000 bundles."""
        bundles = self._generate_bundles(10000)
        user_vector = [120.0, 75.0, 1536.0]

        from algorithms.euclidean import euclidean_distance
        bundle_vectors = [[b.voice_minutes, b.sms_count, b.data_mb] for b in bundles]

        start = time.time()
        result = euclidean_distance(user_vector, bundle_vectors)
        elapsed = time.time() - start

        assert len(result) == 10000
        assert elapsed < 2.0, f"Trop lent: {elapsed:.3f}s"
