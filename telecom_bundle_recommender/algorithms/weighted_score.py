"""Score pondéré de correspondance entre utilisateur et bundles."""

import numpy as np

# Dimensions attendues dans l'ordre [voice, sms, data]
_DIMENSION_KEYS = ["voice", "sms", "data"]
_DEFAULT_WEIGHTS = {"voice": 0.30, "sms": 0.20, "data": 0.50}
_WEIGHT_TOLERANCE = 1e-6


def _validate_weights(weights: dict[str, float]) -> None:
    """Vérifie que la somme des poids vaut ~1.0."""
    total = sum(weights.values())
    if abs(total - 1.0) > _WEIGHT_TOLERANCE:
        raise ValueError(
            f"La somme des poids doit être ~1.0 (obtenu: {total:.6f})"
        )


def weighted_score(
    user_vector: list[float],
    bundle_vectors: list[list[float]],
    weights: dict[str, float] | None = None
) -> list[float]:
    """
    Calcule un score pondéré 0-100 pour chaque bundle (100 = meilleure correspondance).

    Pipeline par bundle :
        1. Normalise chaque dimension par sa plage max
        2. Calcule |user_i - bundle_i| / max_range_i pour chaque dimension
        3. Pondère : weighted_diff = sum(w_i * normalized_diff_i)
        4. Convertit en score : score = 100 * (1 - weighted_diff)

    Args:
        user_vector: [voice, sms, data_mb] de l'utilisateur
        bundle_vectors: liste de [voice, sms, data_mb] pour chaque bundle
        weights: dictionnaire {voice, sms, data} -> float.
                 Par défaut {"voice": 0.30, "sms": 0.20, "data": 0.50}

    Returns:
        Liste de scores dans [0, 100] dans le même ordre que bundle_vectors
    """
    if weights is None:
        weights = _DEFAULT_WEIGHTS.copy()

    _validate_weights(weights)

    user = np.array(user_vector, dtype=float)
    bundles = np.array(bundle_vectors, dtype=float)

    # Stack user + bundles pour calculer les max par dimension
    all_vectors = np.vstack([user, bundles])
    max_ranges = np.max(all_vectors, axis=0)
    max_ranges = np.where(max_ranges == 0, 1.0, max_ranges)  # éviter division par zéro

    # Normaliser les différences par la plage max de chaque dimension
    normalized_user = user / max_ranges
    normalized_bundles = bundles / max_ranges

    # Différence absolue normalisée pour chaque dimension
    diffs = np.abs(normalized_bundles - normalized_user)

    # Appliquer les poids
    w_array = np.array([weights[k] for k in _DIMENSION_KEYS], dtype=float)
    weighted_diffs = np.sum(diffs * w_array, axis=1)

    # Convertir en score 0-100
    scores = 100.0 * (1.0 - weighted_diffs)
    scores = np.clip(scores, 0.0, 100.0)

    return scores.tolist()
