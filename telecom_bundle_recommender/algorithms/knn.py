"""Recommandation par K-Nearest Neighbors."""

import numpy as np
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import MinMaxScaler


class KNNRecommender:
    """Recommandeur basé sur K-Nearest Neighbors."""

    def __init__(self, k: int = 5, metric: str = "euclidean"):
        """
        Initialise le recommandeur KNN.

        Args:
            k: Nombre de voisins à retourner
            metric: Métrique de distance ('euclidean', 'manhattan', 'cosine', 'minkowski')
        """
        self.k = k
        self.metric = metric
        self.scaler = MinMaxScaler()
        self.model = None
        self._is_fitted = False

    def fit(self, bundle_vectors: list[list[float]]) -> None:
        """
        Entraîne le modèle sur les bundles disponibles.

        Args:
            bundle_vectors: liste de [voice, sms, data_mb] pour chaque bundle
        """
        bundles = np.array(bundle_vectors, dtype=float)
        self.scaler.fit(bundles)
        bundles_scaled = self.scaler.transform(bundles)

        self.model = NearestNeighbors(
            n_neighbors=min(self.k, len(bundle_vectors)),
            metric=self.metric,
            algorithm="auto"
        )
        self.model.fit(bundles_scaled)
        self._is_fitted = True

    def recommend(self, user_vector: list[float]) -> tuple[list[int], list[float]]:
        """
        Retourne les indices et distances des k plus proches voisins.

        Args:
            user_vector: [voice, sms, data_mb] de l'utilisateur

        Returns:
            Tuple (indices, distances) des k plus proches voisins
        """
        if not self._is_fitted:
            raise RuntimeError("Le modèle doit être entraîné avec fit() avant recommend()")

        user = np.array(user_vector, dtype=float).reshape(1, -1)
        user_scaled = self.scaler.transform(user)

        distances, indices = self.model.kneighbors(user_scaled)
        return indices.flatten().tolist(), distances.flatten().tolist()

    @property
    def is_fitted(self) -> bool:
        """Indique si le modèle a été entraîné."""
        return self._is_fitted
