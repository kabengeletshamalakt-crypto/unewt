"""Configuration centralisée de l'application."""
import os
from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class Settings:
    """Paramètres de configuration de l'application."""

    # App
    APP_NAME: str = "Telecom Bundle Recommender"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    # Database
    DB_TYPE: Literal["csv", "duckdb", "postgres"] = "csv"
    CSV_PATH: str = "data/bundles.csv"
    DUCKDB_PATH: str = "data/bundles.duckdb"
    DATABASE_URL: str = ""

    # Algorithme
    DEFAULT_K: int = 5
    DEFAULT_METRIC: str = "euclidean"
    MAX_K: int = 50

    # Poids par défaut (doivent sommer à 1.0)
    WEIGHT_VOICE: float = 0.30
    WEIGHT_SMS: float = 0.20
    WEIGHT_DATA: float = 0.50

    # Validation
    MAX_VOICE_MINUTES: int = 100000
    MAX_SMS_COUNT: int = 100000
    MAX_DATA_MB: float = 1024 * 1024 * 10  # 10 TB

    # Performance
    CACHE_TTL: int = 3600
    CHUNK_SIZE: int = 10000

    # UI
    PAGE_TITLE: str = "Bundle Recommender"
    PAGE_ICON: str = "📡"
    PRIMARY_COLOR: str = "#0f4c81"
    SECONDARY_COLOR: str = "#e86a56"

    @property
    def weights(self) -> dict[str, float]:
        """Retourne les poids sous forme de dictionnaire.

        Returns:
            dict[str, float]: Dictionnaire avec les clés 'voice', 'sms', 'data'.
        """
        return {"voice": self.WEIGHT_VOICE, "sms": self.WEIGHT_SMS, "data": self.WEIGHT_DATA}

    def validate_weights(self, w_voice: float, w_sms: float, w_data: float) -> bool:
        """Valide que les poids somment à 1.0.

        Args:
            w_voice: Poids pour la voix.
            w_sms: Poids pour les SMS.
            w_data: Poids pour les données.

        Returns:
            bool: True si la somme est 1.0 à 1e-6 près, False sinon.
        """
        return abs((w_voice + w_sms + w_data) - 1.0) < 1e-6


SETTINGS = Settings()
