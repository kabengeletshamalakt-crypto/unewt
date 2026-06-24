"""Service d'analytics et statistiques."""
from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:
    pass


class AnalyticsService:
    """Fournit des statistiques et visualisations sur les bundles."""

    def __init__(self, bundle_service=None) -> None:
        from services.bundle_service import BundleService

        self.bundle_service = bundle_service or BundleService()

    def get_bundle_statistics(self) -> dict:
        """Statistiques globales."""
        bundles = self.bundle_service.load_bundles()
        prices = [b.price for b in bundles]
        data_vals = [b.data_mb for b in bundles]
        voice_vals = [b.voice_minutes for b in bundles]
        return {
            "total_bundles": len(bundles),
            "avg_price": round(np.mean(prices), 2) if prices else 0,
            "min_price": round(min(prices), 2) if prices else 0,
            "max_price": round(max(prices), 2) if prices else 0,
            "avg_data_mb": round(np.mean(data_vals), 2) if data_vals else 0,
            "avg_voice_minutes": round(np.mean(voice_vals), 2) if voice_vals else 0,
            "categories": self.bundle_service.get_all_categories(),
            "providers": self.bundle_service.get_providers(),
        }

    def get_category_distribution(self) -> dict[str, int]:
        """Distribution par categorie."""
        bundles = self.bundle_service.load_bundles()
        dist: dict[str, int] = {}
        for b in bundles:
            dist[b.category] = dist.get(b.category, 0) + 1
        return dist

    def get_price_distribution(self, bins: int = 10) -> dict:
        """Distribution des prix."""
        bundles = self.bundle_service.load_bundles()
        prices = [b.price for b in bundles]
        if not prices:
            return {"bins": [], "counts": []}
        counts, bin_edges = np.histogram(prices, bins=bins)
        return {
            "bins": [round(float(x), 2) for x in bin_edges[:-1]],
            "counts": [int(x) for x in counts],
            "mean": round(float(np.mean(prices)), 2),
        }

    def get_provider_distribution(self) -> dict[str, int]:
        """Distribution par operateur."""
        bundles = self.bundle_service.load_bundles()
        dist: dict[str, int] = {}
        for b in bundles:
            if b.provider:
                dist[b.provider] = dist.get(b.provider, 0) + 1
        return dist

    def get_popular_bundles(self, limit: int = 10) -> list:
        """Top bundles par popularite."""
        bundles = self.bundle_service.load_bundles()
        sorted_bundles = sorted(
            bundles, key=lambda b: b.popularity_score, reverse=True
        )
        return sorted_bundles[:limit]
