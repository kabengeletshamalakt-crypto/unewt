"""Fixtures pytest partagées."""
import pytest
import numpy as np


@pytest.fixture
def sample_user_vector():
    return [120.0, 75.0, 1536.0]  # voice=120, sms=75, data=1.5GB


@pytest.fixture
def sample_bundle_vectors():
    return [
        [100.0, 50.0, 1024.0],    # bundle 1
        [200.0, 100.0, 2048.0],   # bundle 2
        [120.0, 75.0, 1536.0],    # bundle 3 (identique à user)
        [50.0, 200.0, 512.0],     # bundle 4
        [500.0, 500.0, 5120.0],   # bundle 5
    ]


@pytest.fixture
def sample_bundles():
    """Liste de 5 bundles pour les tests d'intégration."""
    from dataclasses import dataclass

    @dataclass
    class MockBundle:
        id: int
        name: str
        voice_minutes: int
        sms_count: int
        data_mb: float
        price: float
        provider: str = "Test"
        category: str = "standard"
        popularity_score: float = 50.0

        # Alias pour compatibilité
        @property
        def voice(self):
            return self.voice_minutes

        @property
        def sms(self):
            return self.sms_count

    return [
        MockBundle(1, "Bundle Basic", 120, 75, 1536, 9.99),
        MockBundle(2, "Bundle Standard", 200, 150, 5120, 19.99),
        MockBundle(3, "Bundle Premium", 500, 500, 10240, 29.99),
        MockBundle(4, "Bundle Light", 50, 25, 512, 4.99),
        MockBundle(5, "Bundle Max", 1000, 1000, 51200, 49.99),
    ]


@pytest.fixture
def sample_user_request():
    from dataclasses import dataclass

    @dataclass
    class MockUserRequest:
        voice_minutes: int = 120
        sms_count: int = 75
        data_value: float = 1.5
        data_unit: str = "GB"

        @property
        def data_mb(self):
            return self.data_value * 1024

        @property
        def voice(self):
            return self.voice_minutes

        @property
        def sms(self):
            return self.sms_count

        @property
        def feature_vector(self):
            return [float(self.voice_minutes), float(self.sms_count), float(self.data_mb)]

    return MockUserRequest()
