"""Distance euclidienne entre vecteurs."""

import numpy as np
from sklearn.preprocessing import MinMaxScaler


def euclidean_distance(
    user_vector: list[float],
    bundle_vectors: list[list[float]],
    normalize: bool = True
) -> list[float]:
    """
    Calcule la distance euclidienne entre le vecteur utilisateur et chaque bundle.

    Formule: sqrt(sum((user_i - bundle_i)^2))

    Args:
        user_vector: [voice, sms, data_mb] de l'utilisateur
        bundle_vectors: liste de [voice, sms, data_mb] pour chaque bundle
        normalize: si True, normalise avec MinMaxScaler avant calcul

    Returns:
        Liste des distances dans le même ordre que bundle_vectors
    """
    user = np.array(user_vector, dtype=float).reshape(1, -1)
    bundles = np.array(bundle_vectors, dtype=float)

    if normalize:
        scaler = MinMaxScaler()
        scaler.fit(np.vstack([user, bundles]))
        user = scaler.transform(user)
        bundles = scaler.transform(bundles)

    distances = np.sqrt(np.sum((bundles - user) ** 2, axis=1))
    return distances.tolist()
