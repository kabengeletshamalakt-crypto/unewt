"""Service principal de recommandation."""
from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:
    from models.user_request import UserRequest


class RecommendationService:
    """Orchestre le pipeline de recommandation complet."""

    def __init__(self, bundle_service=None, normalization_service=None) -> None:
        from services.bundle_service import BundleService
        from services.normalization_service import NormalizationService
        from algorithms.recommendation_engine import RecommendationEngine

        self.bundle_service = bundle_service or BundleService()
        self.norm_service = normalization_service or NormalizationService()
        self.engine = RecommendationEngine()

    def get_recommendations(
        self, user_request: UserRequest, top_k: int = 5, weights: dict | None = None
    ) -> list:
        """
        Pipeline complet de recommandation.
        1. Charge les bundles
        2. Pretraite (normalisation)
        3. Execute le moteur
        4. Retourne les resultats
        """
        bundles = self.bundle_service.load_bundles()
        if not bundles:
            return []

        self.engine.fit(bundles)
        results = self.engine.recommend(
            user_request, bundles, top_k=top_k, weights=weights
        )
        return results


def get_recommendations(user_request, top_k=5, top_n=None, weights=None, bundle_service=None):
    """Fonction helper pour obtenir les recommandations.
    
    Args:
        user_request: La requête utilisateur.
        top_k: Nombre de résultats à retourner.
        top_n: Alias de top_k (compatibilité).
        weights: Poids personnalisés pour le score pondéré.
        bundle_service: Instance BundleService optionnelle (crée une nouvelle si None).
    """
    k = top_n if top_n is not None else top_k
    service = RecommendationService(bundle_service=bundle_service)
    return service.get_recommendations(user_request, top_k=k, weights=weights)
