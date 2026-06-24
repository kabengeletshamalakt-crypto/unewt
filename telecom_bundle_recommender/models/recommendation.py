"""Modèle de résultat de recommandation."""
from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.bundle import Bundle


@dataclass
class RecommendationResult:
    """Résultat d'une recommandation de bundle."""

    bundle: Bundle
    overall_score: float
    cosine_similarity: float
    weighted_score: float
    euclidean_distance: float
    manhattan_distance: float
    knn_distance: float | None
    delta_voice: int
    delta_sms: int
    delta_data_mb: float

    @property
    def deltas(self) -> dict[str, float | int]:
        """Retourne les deltas sous forme de dictionnaire."""
        return {
            "voice": self.delta_voice,
            "sms": self.delta_sms,
            "data_mb": self.delta_data_mb,
        }
