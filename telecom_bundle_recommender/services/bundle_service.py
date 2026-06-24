"""Service de gestion des bundles telecom."""
from __future__ import annotations

import csv
import os
from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:
    from models.bundle import Bundle


class BundleService:
    """Charge et gere les bundles depuis la source de donnees configuree."""

    def __init__(self, csv_path: str | None = None) -> None:
        if csv_path is None:
            # Auto-detect path relative to this file
            import os
            project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            csv_path = os.path.join(project_root, "data", "bundles.csv")
        self.csv_path = csv_path
        self._bundles: list | None = None

    def load_bundles(self) -> list:
        """Charge tous les bundles depuis le CSV. Avec cache memoire."""
        if self._bundles is not None:
            return self._bundles

        bundles: list = []
        if os.path.exists(self.csv_path):
            with open(self.csv_path, encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    from models.bundle import Bundle

                    bundle = Bundle.from_dict(row)
                    bundles.append(bundle)

        self._bundles = bundles
        return bundles

    def get_bundle_by_id(self, bundle_id: int) -> Bundle | None:
        """Retourne un bundle par son ID."""
        bundles = self.load_bundles()
        for b in bundles:
            if b.id == bundle_id:
                return b
        return None

    def search_bundles(self, query: str) -> list:
        """Recherche textuelle dans les noms et descriptions."""
        query = query.lower()
        bundles = self.load_bundles()
        return [
            b
            for b in bundles
            if query in b.name.lower() or query in b.description.lower()
        ]

    def get_bundles_by_category(self, category: str) -> list:
        """Filtre par categorie."""
        bundles = self.load_bundles()
        return [b for b in bundles if b.category.lower() == category.lower()]

    def get_all_categories(self) -> list[str]:
        """Retourne toutes les categories uniques."""
        bundles = self.load_bundles()
        return sorted({b.category for b in bundles})

    def get_providers(self) -> list[str]:
        """Retourne tous les operateurs uniques."""
        bundles = self.load_bundles()
        return sorted({b.provider for b in bundles if b.provider})

    def get_feature_matrix(self) -> np.ndarray:
        """Retourne la matrice de features pour les algorithmes."""
        bundles = self.load_bundles()
        return np.array(
            [[b.voice_minutes, b.sms_count, b.data_mb] for b in bundles],
            dtype=float,
        )

    def reload(self) -> None:
        """Force le rechargement des bundles."""
        self._bundles = None
