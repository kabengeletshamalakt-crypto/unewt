"""Modèle de bundle telecom."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Bundle:
    """Représente un forfait telecom."""

    id: int
    name: str
    voice_minutes: int
    sms_count: int
    data_mb: float
    price: float
    provider: str = ""
    category: str = "standard"
    description: str = ""
    popularity_score: float = 50.0

    # Alias pour compatibilité avec recommendation_engine
    @property
    def voice(self) -> int:
        return self.voice_minutes

    @property
    def sms(self) -> int:
        return self.sms_count

    @classmethod
    def from_dict(cls, data: dict) -> Bundle:
        """Crée un Bundle depuis un dictionnaire (CSV)."""
        return cls(
            id=int(data.get("id", 0)),
            name=data.get("name", ""),
            voice_minutes=int(data.get("voice_minutes", 0)),
            sms_count=int(data.get("sms_count", 0)),
            data_mb=float(data.get("data_mb", 0)),
            price=float(data.get("price", 0)),
            provider=data.get("provider", ""),
            category=data.get("category", "standard"),
            description=data.get("description", ""),
            popularity_score=float(data.get("popularity_score", 50.0)),
        )
