"""Similarité cosinus entre vecteurs."""

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity as sklearn_cosine_similarity


def cosine_similarity(
    user_vector: list[float],
    bundle_vectors: list[list[float]],
    normalize: bool = False
) -> list[float]:
    """
    Calcule la similarité cosinus entre le vecteur utilisateur et chaque bundle.

    Formule: (A·B) / (||A|| × ||B||)

    Args:
        user_vector: [voice, sms, data_mb] de l'utilisateur
        bundle_vectors: liste de [voice, sms, data_mb] pour chaque bundle
        normalize: si True, normalise les vecteurs avant calcul

    Returns:
        Liste des similarités dans [0, 1] (1 = identique)
    """
    user = np.array(user_vector, dtype=float).reshape(1, -1)
    bundles = np.array(bundle_vectors, dtype=float)

    if normalize:
        from sklearn.preprocessing import MinMaxScaler

        scaler = MinMaxScaler()
        scaler.fit(np.vstack([user, bundles]))
        user = scaler.transform(user)
        bundles = scaler.transform(bundles)

    similarities = sklearn_cosine_similarity(user, bundles).flatten()
    return similarities.tolist()
