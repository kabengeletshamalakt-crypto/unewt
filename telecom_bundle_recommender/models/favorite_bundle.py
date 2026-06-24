"""Modèle de données pour les forfaits favoris de l'utilisateur."""
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from models.user_request import UserRequest


@dataclass(frozen=True)
class FavoriteBundle:
    """Représente un forfait favori sauvegardé par l'utilisateur.

    Attributes:
        id: Identifiant unique du favori (None si non persisté).
        user_request: La requête utilisateur associée.
        recommended_bundle_id: Identifiant du forfait recommandé.
        bundle_name: Nom du forfait recommandé.
        note: Note personnelle de l'utilisateur.
        created_at: Date et heure de création du favori.
    """

    id: Optional[int]
    user_request: UserRequest
    recommended_bundle_id: int
    bundle_name: str
    note: str = ""
    created_at: datetime = field(default_factory=datetime.now)

    def to_dict(self) -> dict:
        """Convertit le favori en dictionnaire.

        Returns:
            dict: Représentation dict de l'instance.
        """
        return {
            "id": self.id,
            "user_request": self.user_request.to_dict(),
            "recommended_bundle_id": self.recommended_bundle_id,
            "bundle_name": self.bundle_name,
            "note": self.note,
            "created_at": self.created_at.isoformat(),
        }

    def __str__(self) -> str:
        """Retourne une représentation lisible du favori.

        Returns:
            str: Chaîne formatée avec les infos du favori.
        """
        return (
            f"FavoriteBundle(id={self.id}, bundle='{self.bundle_name}', "
            f"created_at='{self.created_at.strftime('%Y-%m-%d %H:%M')}')"
        )
