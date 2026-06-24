"""Heatmap visualization for proximity analysis between user needs and bundles."""
import plotly.graph_objects as go
import numpy as np

from visualizations.theme import SUCCESS, ERROR, WARNING, color_with_alpha, get_plotly_template


def create_proximity_heatmap(user_request, results: list) -> go.Figure:
    """
    Matrice 3xN (dimensions x top bundles).

    Valeurs = difference normalisee entre user et bundle pour chaque dimension.
    Colorscale RdYlGn (vert=proche, rouge=loin).

    Args:
        user_request: User request object with voice_minutes, sms_count, data_mb.
        results: List of recommendation result objects.

    Returns:
        plotly.graph_objects.Figure: Heatmap figure.
    """
    if not results:
        fig = go.Figure()
        fig.update_layout(
            title="Aucun resultat a afficher",
            template="plotly_white",
            height=350,
        )
        return fig

    # Limiter aux top 8 pour la lisibilite
    top_results = results[:8]
    bundle_names = [r.bundle.name for r in top_results]
    dimensions = ["Voix (min)", "SMS", "Data (MB)"]

    # Extraire les valeurs utilisateur
    user_values = np.array([
        float(user_request.voice_minutes),
        float(user_request.sms_count),
        float(user_request.data_mb),
    ])

    # Construire la matrice des differences normalisees
    # Pour chaque bundle, calculer |user - bundle| / max(user, bundle)
    diff_matrix = np.zeros((3, len(top_results)))
    for j, r in enumerate(top_results):
        bundle_values = np.array([
            float(r.bundle.voice_minutes),
            float(r.bundle.sms_count),
            float(r.bundle.data_mb),
        ])
        max_vals = np.maximum(user_values, bundle_values)
        max_vals[max_vals == 0] = 1.0  # eviter division par zero
        diff = np.abs(user_values - bundle_values) / max_vals * 100  # en pourcentage
        diff_matrix[:, j] = diff

    # Texte de hover avec valeurs brutes
    hover_text = []
    for i, dim in enumerate(dimensions):
        row = []
        for j, r in enumerate(top_results):
            bundle_val = [r.bundle.voice_minutes, r.bundle.sms_count, r.bundle.data_mb][i]
            user_val = user_values[i]
            row.append(
                f"<b>{dim}</b><br>"
                f"Bundle: {bundle_val:,.0f}<br>"
                f"Vous: {user_val:,.0f}<br>"
                f"Ecart: {diff_matrix[i, j]:.1f}%"
            )
        hover_text.append(row)

    fig = go.Figure(
        data=go.Heatmap(
            z=diff_matrix,
            x=bundle_names,
            y=dimensions,
            colorscale=[
                [0, ERROR],
                [0.3, WARNING],
                [0.7, color_with_alpha(SUCCESS, 0.6)],
                [1, SUCCESS],
            ],  # Rouge = loin, Vert = proche
            zmin=0,
            zmax=100,
            text=np.round(diff_matrix, 1),
            texttemplate="%{text}%",
            textfont={"size": 12},
            hoverongaps=False,
            hoverinfo="text",
            hovertext=hover_text,
            colorbar=dict(
                title="Ecart (%)",
                titleside="right",
                tickfont={"size": 11},
            ),
        )
    )

    fig.update_layout(
        title=dict(
            text="Carte de chaleur: Ecarts par dimension",
            font={"size": 18},
            x=0.5,
        ),
        xaxis=dict(tickangle=-30, tickfont={"size": 11}),
        yaxis=dict(tickfont={"size": 12}),
        height=350,
        margin=dict(l=100, r=40, t=80, b=100),
    )
    fig.update_layout(**get_plotly_template()["layout"])
    return fig
