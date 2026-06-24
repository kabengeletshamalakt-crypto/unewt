"""Système de design — Palette Slate & Teal.

Fichier source unique de vérité pour toutes les couleurs et styles
du projet Telecom Bundle Recommender.
"""

# === COULEURS ===

# Primary
PRIMARY = "#0f4c81"           # Bleu profond élégant (Classic Blue Pantone)
PRIMARY_LIGHT = "#1a6fa6"     # Bleu moyen
PRIMARY_DARK = "#0a3659"      # Bleu très foncé

# Secondary
SECONDARY = "#e86a56"         # Corail chaleureux
SECONDARY_LIGHT = "#f08a7a"   # Corail clair

# Accent / Semantic
SUCCESS = "#0d9488"           # Teal (succès - moderne, pas le vert Bootstrap)
WARNING = "#f59e0b"           # Amber (avertissement)
ERROR = "#ef4444"             # Red 500 (erreur)
INFO = "#3b82f6"              # Blue 500 (info)

# Accent supplémentaires
ACCENT = "#8b5cf6"            # Violet doux
TEAL = "#14b8a6"              # Teal clair

# Surfaces
BACKGROUND = "#f8fafc"        # Slate 50 (très clair, plus sophistiqué que blanc/gris)
SURFACE = "#ffffff"           # Blanc pur (cartes)
SURFACE_ELEVATED = "#ffffff"  # Blanc avec ombre

# Text
TEXT_PRIMARY = "#0f172a"      # Slate 900 (presque noir, plus doux)
TEXT_SECONDARY = "#64748b"    # Slate 500 (gris moyen)
TEXT_MUTED = "#94a3b8"        # Slate 400 (gris clair)
TEXT_ON_PRIMARY = "#ffffff"   # Blanc sur fond primary

# Borders
BORDER = "#e2e8f0"            # Slate 200
BORDER_LIGHT = "#f1f5f9"      # Slate 100

# Semantic backgrounds
SUCCESS_BG = "#f0fdfa"        # Teal 50
WARNING_BG = "#fffbeb"        # Amber 50
ERROR_BG = "#fef2f2"          # Red 50
INFO_BG = "#eff6ff"           # Blue 50

# Chart palette (5 couleurs harmonieuses pour les graphiques)
CHART_COLORS = ["#0f4c81", "#e86a56", "#0d9488", "#f59e0b", "#8b5cf6"]


# === HELPERS ===


def get_chart_color(index: int) -> str:
    """Retourne une couleur de la palette par index (cycle automatique)."""
    return CHART_COLORS[index % len(CHART_COLORS)]


def color_with_alpha(hex_color: str, alpha: float) -> str:
    """Ajoute de la transparence à une couleur hex.

    Args:
        hex_color: Couleur au format hex (#RRGGBB).
        alpha: Niveau de transparence entre 0.0 et 1.0.

    Returns:
        Chaîne rgba correspondante.
    """
    hex_color = hex_color.lstrip("#")
    r, g, b = int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)
    return f"rgba({r}, {g}, {b}, {alpha})"


def get_plotly_template() -> dict:
    """Retourne un template Plotly custom avec le design system Slate & Teal.

    Returns:
        Dictionnaire de configuration du template Plotly.
    """
    return {
        "layout": {
            "paper_bgcolor": SURFACE,
            "plot_bgcolor": SURFACE,
            "font": {"family": "Inter, sans-serif", "color": TEXT_PRIMARY, "size": 13},
            "title": {"font": {"size": 16, "color": TEXT_PRIMARY, "family": "Inter, sans-serif"}},
            "xaxis": {
                "gridcolor": BORDER_LIGHT,
                "linecolor": BORDER,
                "tickfont": {"color": TEXT_SECONDARY, "size": 11},
                "title": {"font": {"color": TEXT_SECONDARY, "size": 12}},
            },
            "yaxis": {
                "gridcolor": BORDER_LIGHT,
                "linecolor": BORDER,
                "tickfont": {"color": TEXT_SECONDARY, "size": 11},
                "title": {"font": {"color": TEXT_SECONDARY, "size": 12}},
            },
            "colorway": CHART_COLORS,
            "margin": {"l": 50, "r": 20, "t": 60, "b": 40},
        }
    }
