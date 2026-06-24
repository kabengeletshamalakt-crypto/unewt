"""Bar chart visualization for bundle comparison."""
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from visualizations.theme import CHART_COLORS, get_plotly_template, TEXT_PRIMARY, TEXT_SECONDARY


def create_comparison_bar_chart(results: list) -> go.Figure:
    """
    Barres groupees par bundle avec euclidean, manhattan, cosine (inverse), weighted_score.

    X = noms de bundles, Y = valeurs normalisees.
    Hover informatif avec les valeurs brutes.

    Args:
        results: List of recommendation result objects, each containing
                 bundle, euclidean_distance, manhattan_distance,
                 cosine_similarity, weighted_score.

    Returns:
        plotly.graph_objects.Figure: Grouped bar chart figure.
    """
    if not results:
        fig = go.Figure()
        fig.update_layout(
            title="Aucun resultat a afficher",
            template="plotly_white",
            height=450,
        )
        return fig

    # Limiter aux top 10 pour la lisibilite
    top_results = results[:10]
    bundle_names = [r.bundle.name for r in top_results]

    # Extraire les metriques brutes
    euclidean_raw = [r.euclidean_distance for r in top_results]
    manhattan_raw = [r.manhattan_distance for r in top_results]
    cosine_raw = [r.cosine_similarity for r in top_results]
    weighted_raw = [r.weighted_score for r in top_results]

    # Normaliser chaque metrique sur [0, 100] independamment
    def _normalize(values: list[float]) -> list[float]:
        min_v = min(values)
        max_v = max(values)
        if max_v == min_v:
            return [50.0] * len(values)
        return [(v - min_v) / (max_v - min_v) * 100 for v in values]

    euclidean_norm = _normalize(euclidean_raw)
    manhattan_norm = _normalize(manhattan_raw)
    # Cosine: inverser car plus c'est proche de 1, mieux c'est
    cosine_inv_raw = [1.0 - c for c in cosine_raw]
    cosine_norm = _normalize(cosine_inv_raw)
    weighted_norm = _normalize(weighted_raw)

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            name="Euclidean",
            x=bundle_names,
            y=euclidean_norm,
            marker_color=CHART_COLORS[0],
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Euclidean (normalise): %{y:.1f}<br>"
                "Valeur brute: %{customdata:.2f}<extra></extra>"
            ),
            customdata=euclidean_raw,
        )
    )
    fig.add_trace(
        go.Bar(
            name="Manhattan",
            x=bundle_names,
            y=manhattan_norm,
            marker_color=CHART_COLORS[1],
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Manhattan (normalise): %{y:.1f}<br>"
                "Valeur brute: %{customdata:.2f}<extra></extra>"
            ),
            customdata=manhattan_raw,
        )
    )
    fig.add_trace(
        go.Bar(
            name="Cosine (inverse)",
            x=bundle_names,
            y=cosine_norm,
            marker_color=CHART_COLORS[2],
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Cosine inverse (normalise): %{y:.1f}<br>"
                "Valeur brute: %{customdata:.4f}<extra></extra>"
            ),
            customdata=cosine_raw,
        )
    )
    fig.add_trace(
        go.Bar(
            name="Score pondere",
            x=bundle_names,
            y=weighted_norm,
            marker_color=CHART_COLORS[4],
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Score pondere (normalise): %{y:.1f}<br>"
                "Valeur brute: %{customdata:.2f}<extra></extra>"
            ),
            customdata=weighted_raw,
        )
    )

    fig.update_layout(
        barmode="group",
        title=dict(
            text="Comparaison des metriques par bundle (Top 10)",
            font={"size": 18},
            x=0.5,
        ),
        xaxis=dict(title="Bundle", tickangle=-30, tickfont={"size": 11}),
        yaxis=dict(title="Score normalise (0-100)", range=[0, 110]),
        legend=dict(
            orientation="h", yanchor="bottom", y=-0.25, xanchor="center", x=0.5
        ),
        height=500,
        margin=dict(l=60, r=40, t=80, b=120),
    )
    fig.update_layout(**get_plotly_template()["layout"])
    return fig
