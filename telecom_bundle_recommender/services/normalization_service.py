"""Service de pretraitement et normalisation des donnees."""
from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

if TYPE_CHECKING:
    from models.bundle import Bundle
    from models.user_request import UserRequest


class NormalizationService:
    """Gere la normalisation des features pour les algorithmes ML."""

    def __init__(self) -> None:
        self._scaler: MinMaxScaler | None = None

    def create_feature_matrix(self, bundles: list) -> np.ndarray:
        """
        Cree la matrice de features a partir des bundles.
        Shape: (n_bundles, 3) avec [voice_minutes, sms_count, data_mb]
        """
        return np.array(
            [[b.voice_minutes, b.sms_count, b.data_mb] for b in bundles],
            dtype=float,
        )

    def get_scaler(self, bundles: list) -> MinMaxScaler:
        """Retourne un MinMaxScaler fitte sur les bundles. Avec cache."""
        if self._scaler is None:
            matrix = self.create_feature_matrix(bundles)
            self._scaler = MinMaxScaler()
            self._scaler.fit(matrix)
        return self._scaler

    def normalize_features(self, bundles: list) -> np.ndarray:
        """Normalise les features des bundles."""
        scaler = self.get_scaler(bundles)
        matrix = self.create_feature_matrix(bundles)
        return scaler.transform(matrix)

    def scale_user_request(self, user_request, bundles: list) -> np.ndarray:
        """Normalise la demande utilisateur avec le scaler des bundles."""
        scaler = self.get_scaler(bundles)
        user_vector = np.array(user_request.feature_vector, dtype=float).reshape(1, -1)
        return scaler.transform(user_vector)

    def handle_missing_values(self, features: np.ndarray) -> np.ndarray:
        """Impute les valeurs manquantes par la mediane de chaque colonne."""
        df = pd.DataFrame(features)
        return df.fillna(df.median()).to_numpy()
