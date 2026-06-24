"""Tests pour la normalisation."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

import numpy as np
from sklearn.preprocessing import MinMaxScaler


class TestNormalization:
    def test_minmax_scaler(self):
        """Le scaler MinMax fonctionne correctement."""
        data = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0], [7.0, 8.0, 9.0]])
        scaler = MinMaxScaler()
        scaled = scaler.fit_transform(data)
        # Vérifier que les valeurs sont dans [0, 1]
        assert np.all(scaled >= 0.0)
        assert np.all(scaled <= 1.0)
        # Vérifier que min = 0 et max = 1 pour chaque colonne
        assert np.allclose(scaled.min(axis=0), 0.0)
        assert np.allclose(scaled.max(axis=0), 1.0)

    def test_feature_matrix_shape(self, sample_bundle_vectors):
        """La shape de la matrice de features est correcte."""
        matrix = np.array(sample_bundle_vectors, dtype=float)
        assert matrix.shape == (5, 3)  # 5 bundles, 3 features

    def test_missing_values(self):
        """Imputation par médiane."""
        import pandas as pd

        # Créer une matrice avec des valeurs manquantes
        data = np.array([
            [1.0, 2.0, np.nan],
            [3.0, np.nan, 6.0],
            [5.0, 4.0, 9.0],
        ])
        df = pd.DataFrame(data)
        imputed = df.fillna(df.median()).to_numpy()

        # Vérifier qu'il n'y a plus de NaN
        assert not np.any(np.isnan(imputed))

        # Vérifier les valeurs imputées
        # Colonne 1 (index 1): médiane de [2.0, NaN, 4.0] = 3.0
        assert imputed[1, 1] == 3.0
        # Colonne 2 (index 2): médiane de [NaN, 6.0, 9.0] = 7.5
        assert imputed[0, 2] == 7.5
