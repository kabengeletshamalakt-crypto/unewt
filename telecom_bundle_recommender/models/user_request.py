"""Modèle de requête utilisateur."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class UserRequest:
    """Représente une requête utilisateur pour trouver un forfait."""

    voice_minutes: int
    sms_count: int
    data_value: float
    data_unit: str = "GB"

    @property
    def data_mb(self) -> float:
        """Convertit la data en MB selon l'unite."""
        unit = self.data_unit.upper()
        if unit == "GB":
            return self.data_value * 1024
        if unit == "TB":
            return self.data_value * 1024 * 1024
        return self.data_value

    @property
    def data_gb(self) -> float:
        """Retourne la data en GB."""
        return self.data_mb / 1024

    @property
    def data_tb(self) -> float:
        """Retourne la data en TB."""
        return self.data_mb / 1024 / 1024

    @property
    def voice(self) -> int:
        """Alias pour voice_minutes (compatibilité recommendation_engine)."""
        return self.voice_minutes

    @property
    def sms(self) -> int:
        """Alias pour sms_count (compatibilité recommendation_engine)."""
        return self.sms_count

    @property
    def feature_vector(self) -> list[float]:
        """Retourne le vecteur de features [voice, sms, data_mb]."""
        return [float(self.voice_minutes), float(self.sms_count), float(self.data_mb)]
