"""Service de gestion des favoris utilisateur."""
from __future__ import annotations

import json
import os
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.bundle import Bundle
    from models.user_request import UserRequest


class FavoriteService:
    """Gere la persistence des bundles favoris en JSON local."""

    FAVORITES_FILE = "data/favorites.json"

    def __init__(self) -> None:
        self._favorites: list | None = None
        self._ensure_file()

    def _ensure_file(self) -> None:
        """Cree le fichier s'il n'existe pas."""
        os.makedirs(os.path.dirname(self.FAVORITES_FILE), exist_ok=True)
        if not os.path.exists(self.FAVORITES_FILE):
            with open(self.FAVORITES_FILE, "w") as f:
                json.dump([], f)

    def _load(self) -> list[dict]:
        """Charge les favoris depuis le JSON."""
        with open(self.FAVORITES_FILE) as f:
            return json.load(f)

    def _save(self, favorites: list[dict]) -> None:
        """Sauvegarde les favoris dans le JSON."""
        with open(self.FAVORITES_FILE, "w") as f:
            json.dump(favorites, f, indent=2, default=str)

    def add_favorite(
        self, user_request: UserRequest, bundle: Bundle, note: str = ""
    ) -> dict:
        """Ajoute un favori."""
        favorites = self._load()
        fav_id = len(favorites) + 1
        fav = {
            "id": fav_id,
            "user_request": user_request.to_dict(),
            "recommended_bundle_id": bundle.id,
            "bundle_name": bundle.name,
            "note": note,
            "created_at": datetime.now().isoformat(),
        }
        favorites.append(fav)
        self._save(favorites)
        self._favorites = None
        return fav

    def get_favorites(self) -> list[dict]:
        """Retourne tous les favoris."""
        return self._load()

    def remove_favorite(self, favorite_id: int) -> bool:
        """Supprime un favori par ID."""
        favorites = self._load()
        new_favs = [f for f in favorites if f["id"] != favorite_id]
        if len(new_favs) < len(favorites):
            self._save(new_favs)
            self._favorites = None
            return True
        return False

    def clear_favorites(self) -> None:
        """Supprime tous les favoris."""
        self._save([])
        self._favorites = None
