"""Moteur de recommandation orchestrant tous les algorithmes de similarité."""

from __future__ import annotations

import numpy as np
from typing import TYPE_CHECKING

from algorithms.euclidean import euclidean_distance
from algorithms.manhattan import manhattan_distance
from algorithms.cosine import cosine_similarity
from algorithms.knn import KNNRecommender
from algorithms.weighted_score import weighted_score

if TYPE_CHECKING:
    from models.bundle import Bundle
    from models.user_request import UserRequest
    from models.recommendation import RecommendationResult


class RecommendationEngine:
    """
    Moteur de recommandation qui combine plusieurs algorithmes de similarité
    pour produire un classement global des bundles recommandés.
    """

    # Coefficients pour le score combiné
    _COSINE_WEIGHT = 0.40
    _WEIGHTED_WEIGHT = 0.25
    _KNN_WEIGHT = 0.20
    _EUCLIDEAN_WEIGHT = 0.10
    _MANHATTAN_WEIGHT = 0.05

    def __init__(self, k: int = 5, metric: str = "euclidean"):
        """
        Initialise le moteur de recommandation.

        Args:
            k: Nombre de voisins pour KNN
            metric: Métrique de distance pour KNN
        """
        self.k = k
        self.metric = metric
        self.knn = KNNRecommender(k=k, metric=metric)
        self._bundle_vectors: list[list[float]] = []
        self._bundles: list[Bundle] = []

    def fit(self, bundles: list[Bundle]) -> None:
        """
        Prépare le moteur avec les bundles disponibles.

        Args:
            bundles: Liste des bundles disponibles
        """
        self._bundles = bundles
        self._bundle_vectors = [
            [bundle.voice, bundle.sms, bundle.data_mb]
            for bundle in bundles
        ]
        self.knn.fit(self._bundle_vectors)

    def recommend(
        self,
        user_request: UserRequest,
        bundles: list[Bundle] | None = None,
        top_k: int = 5,
        weights: dict[str, float] | None = None
    ) -> list[RecommendationResult]:
        """
        Pipeline complet de recommandation.

        Étapes :
            1. Extrait la feature matrix des bundles
            2. Extrait le vecteur utilisateur
            3. Exécute tous les algorithmes (euclidean, manhattan, cosine, knn, weighted_score)
            4. Combine en overall_score selon la formule :
               overall = 40%*cosine + 25%*weighted + 20%*(1/(1+knn_dist)) +
                         10%*(1/(1+euclidean)) + 5%*(1/(1+manhattan))
            5. Calcule les deltas
            6. Classe par overall_score décroissant
            7. Retourne les top_k RecommendationResult

        Args:
            user_request: Requête de l'utilisateur
            bundles: Liste des bundles (utilise ceux du fit() si None)
            top_k: Nombre de recommandations à retourner
            weights: Poids pour le score pondéré

        Returns:
            Liste des RecommendationResult classés par score décroissant
        """
        if bundles is not None:
            self.fit(bundles)

        if not self.knn.is_fitted or not self._bundles:
            raise RuntimeError("Le moteur doit être entraîné avec fit() avant recommend()")

        user_vector = [user_request.voice, user_request.sms, user_request.data_mb]

        # 3. Exécute tous les algorithmes
        euclidean_dists = euclidean_distance(user_vector, self._bundle_vectors, normalize=True)
        manhattan_dists = manhattan_distance(user_vector, self._bundle_vectors, normalize=True)
        cosine_sims = cosine_similarity(user_vector, self._bundle_vectors, normalize=False)
        weighted_scores = weighted_score(user_vector, self._bundle_vectors, weights=weights)
        knn_indices, knn_distances = self.knn.recommend(user_vector)

        # Créer un mapping index -> distance KNN
        knn_dist_map = {idx: dist for idx, dist in zip(knn_indices, knn_distances)}

        # 4. Calcule le overall_score pour chaque bundle
        results: list[RecommendationResult] = []
        for i, bundle in enumerate(self._bundles):
            euc_dist = euclidean_dists[i]
            man_dist = manhattan_dists[i]
            cos_sim = cosine_sims[i]
            w_score = weighted_scores[i]
            knn_dist = knn_dist_map.get(i, float("inf"))

            # Normaliser les distances en scores [0, 1]
            euc_score = 1.0 / (1.0 + euc_dist)
            man_score = 1.0 / (1.0 + man_dist)
            knn_score = 1.0 / (1.0 + knn_dist)

            # Similarité cosinus est déjà dans [0, 1], mais clip au cas où
            cos_score = float(np.clip(cos_sim, 0.0, 1.0))
            w_score_norm = float(np.clip(w_score, 0.0, 100.0)) / 100.0

            # Score combiné
            overall = (
                self._COSINE_WEIGHT * cos_score
                + self._WEIGHTED_WEIGHT * w_score_norm
                + self._KNN_WEIGHT * knn_score
                + self._EUCLIDEAN_WEIGHT * euc_score
                + self._MANHATTAN_WEIGHT * man_score
            )

            # 5. Calcule les deltas
            delta_voice = user_request.voice - bundle.voice
            delta_sms = user_request.sms - bundle.sms
            delta_data = user_request.data_mb - bundle.data_mb

            # Crée le résultat
            from models.recommendation import RecommendationResult

            result = RecommendationResult(
                bundle=bundle,
                overall_score=round(overall, 6),
                cosine_similarity=round(cos_score, 6),
                weighted_score=round(w_score, 2),
                euclidean_distance=round(euc_dist, 6),
                manhattan_distance=round(man_dist, 6),
                knn_distance=round(knn_dist, 6) if knn_dist != float("inf") else None,
                delta_voice=delta_voice,
                delta_sms=delta_sms,
                delta_data_mb=delta_data,
            )
            results.append(result)

        # 6. Classe par overall_score décroissant
        results.sort(key=lambda r: r.overall_score, reverse=True)

        # 7. Retourne top_k
        return results[:top_k]
