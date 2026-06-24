# Telecom Bundle Recommender

Application de recommandation de forfaits telecom basee sur l'apprentissage automatique. L'application analyse les besoins de l'utilisateur (minutes d'appel, SMS, data) et recommande les forfaits les plus adaptes parmi un catalogue d'operateurs.

## Description du projet

Ce projet implemente un moteur de recommandation qui combine plusieurs algorithmes de similarite pour proposer les meilleurs forfaits telecom :
- **Similarite cosinus** (40%) : mesure l'alignement des vecteurs
- **Score pondere** (25%) : evalue la correspondance dimension par dimension
- **K-Nearest Neighbors** (20%) : trouve les voisins les plus proches
- **Distance euclidienne** (10%) : mesure la distance geometrique
- **Distance de Manhattan** (5%) : mesure la distance en grille

## Stack technique

- **Python 3.12+**
- **Streamlit** : interface utilisateur interactive
- **scikit-learn** : algorithmes ML (KNN, MinMaxScaler, cosine similarity)
- **NumPy** : calculs numeriques
- **Pandas** : manipulation de donnees
- **Plotly** : visualisations interactives
- **DuckDB** : base de donnees analytique embarquee
- **pytest** : tests unitaires, d'integration et de performance
- **Docker** : conteneurisation et deploiement

## Installation locale

### Prerequis

- Python 3.12 ou superieur
- pip

### Etapes

1. Cloner le repository :
```bash
git clone <repo-url>
cd telecom_bundle_recommender
```

2. Creer un environnement virtuel :
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. Installer les dependances :
```bash
pip install -r requirements.txt
```

4. Configurer les secrets (optionnel) :
```bash
cp .streamlit/secrets.toml.template .streamlit/secrets.toml
# Editer .streamlit/secrets.toml avec vos configurations
```

## Lancement avec Streamlit

```bash
streamlit run app.py
```

L'application sera accessible sur http://localhost:8501

## Docker

### Construction de l'image

```bash
docker build -t telecom-recommender .
```

### Lancement avec Docker

```bash
docker run -p 8501:8501 -v $(pwd)/data:/app/data telecom-recommender
```

### Lancement avec Docker Compose

```bash
docker-compose up --build
```

### Arret

```bash
docker-compose down
```

## Structure du projet

```
telecom_bundle_recommender/
├── algorithms/              # Algorithmes de similarite
│   ├── euclidean.py         # Distance euclidienne
│   ├── manhattan.py         # Distance de Manhattan
│   ├── cosine.py            # Similarite cosinus
│   ├── knn.py               # K-Nearest Neighbors
│   ├── weighted_score.py    # Score pondere
│   └── recommendation_engine.py  # Moteur de recommandation
├── models/                  # Modeles de donnees
│   ├── bundle.py            # Forfait telecom
│   ├── user_request.py      # Requete utilisateur
│   └── recommendation.py    # Resultat de recommandation
├── services/                # Services metier
│   ├── bundle_service.py    # Gestion des forfaits
│   ├── recommendation_service.py  # Service de recommandation
│   ├── normalization_service.py   # Normalisation des donnees
│   ├── analytics_service.py       # Statistiques et analytics
│   └── favorite_service.py        # Gestion des favoris
├── tests/                   # Tests
│   ├── unit/                # Tests unitaires
│   ├── integration/         # Tests d'integration
│   └── performance/         # Tests de performance
├── pages/                   # Pages Streamlit
├── visualizations/          # Modules de visualisation
├── database/                # Couche d'acces aux donnees
├── config/                  # Configuration
├── utils/                   # Utilitaires
├── data/                    # Donnees (CSV, JSON)
├── .streamlit/              # Configuration Streamlit
│   ├── config.toml          # Theme et server
│   └── secrets.toml         # Secrets (non versionne)
├── requirements.txt         # Dependances Python
├── packages.txt             # Dependances systeme
├── Dockerfile               # Conteneurisation
├── docker-compose.yml       # Orchestration Docker
└── README.md                # Ce fichier
```

## Algorithmes utilises

### Distance Euclidienne
```
d = sqrt(sum((user_i - bundle_i)^2))
```
Mesure la distance geometrique dans l'espace des features. Normalisee avec MinMaxScaler.

### Distance de Manhattan
```
d = sum(|user_i - bundle_i|)
```
Mesure la distance en suivant une grille. Plus robuste aux outliers.

### Similarite Cosinus
```
sim = (A . B) / (||A|| * ||B||)
```
Mesure l'angle entre les vecteurs. Insensible a l'amplitude, sensible a la proportion.

### K-Nearest Neighbors
Algorithme de clustering qui trouve les k bundles les plus proches dans l'espace normalise.

### Score Pondere
```
score = 100 * (1 - sum(w_i * |user_i - bundle_i| / max_range_i))
```
Attribue un score 0-100 base sur les differences ponderees par dimension (voice: 30%, SMS: 20%, data: 50%).

### Score Combine
```
overall = 40% * cosine + 25% * weighted + 20% * knn + 10% * euclidean + 5% * manhattan
```

## Tests

### Execution des tests

```bash
# Tous les tests
pytest

# Tests unitaires uniquement
pytest tests/unit/

# Tests d'integration
pytest tests/integration/

# Tests de performance
pytest tests/performance/

# Avec couverture
pytest --cov=. --cov-report=html

# Avec benchmark
pytest --benchmark-only
```

### Structure des tests

- **tests/unit/** : Tests des algorithmes individuels (euclidean, manhattan, cosine, knn, weighted_score, normalization)
- **tests/integration/** : Tests du pipeline complet de recommandation
- **tests/performance/** : Tests de performance avec seuils de temps

## Screenshots

*Placeholder : Ajouter des captures d'ecran de l'application ici*

## License

MIT
