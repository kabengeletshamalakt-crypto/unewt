"""Distribution plot visualization for bundle price analysis."""
import plotly.graph_objects as go
import numpy as np
from scipy import stats

from visualizations.theme import CHART_COLORS, PRIMARY, ERROR, TEXT_SECONDARY, color_with_alpha, get_plotly_template


def create_price_distribution(bundles: list) -> go.Figure:
    """
    Histogramme des prix avec KDE overlay et ligne verticale pour le prix moyen.

    Args:
        bundles: List of bundle objects with price attribute.

    Returns:
        plotly.graph_objects.Figure: Distribution plot figure.
    """
    if not bundles:
        fig = go.Figure()
        fig.update_layout(
            title="Aucun bundle a afficher",
            template="plotly_white",
            height=400,
        )
        return fig

    prices = [float(b.price) for b in bundles]
    mean_price = np.mean(prices)
    median_price = np.median(prices)

    # Creer l'histogramme
    fig = go.Figure()

    fig.add_trace(
        go.Histogram(
            x=prices,
            nbinsx=max(10, min(30, len(prices) // 3)),
            name="Distribution",
            marker_color=color_with_alpha(PRIMARY, 0.7),
            marker_line_color=PRIMARY,
            marker_line_width=1.5,
            opacity=0.75,
            hovertemplate="Prix: %{x:,.0f} FCFA<br>Count: %{y}<extra></extra>",
        )
    )

    # KDE overlay si suffisamment de donnees
    if len(prices) >= 5:
        kde_x = np.linspace(min(prices), max(prices), 200)
        try:
            kde = stats.gaussian_kde(prices)
            kde_y = kde(kde_x)
            # Normaliser pour superposer sur l'histogramme
            hist, _ = np.histogram(prices, bins=max(10, min(30, len(prices) // 3)))
            scale_factor = max(hist) / max(kde_y) * 0.8 if max(kde_y) > 0 else 1
            kde_y_scaled = kde_y * scale_factor

            fig.add_trace(
                go.Scatter(
                    x=kde_x,
                    y=kde_y_scaled,
                    mode="lines",
                    name="Densite (KDE)",
                    line=dict(color=ERROR, width=2.5),
                    hovertemplate="Prix: %{x:,.0f} FCFA<extra></extra>",
                )
            )
        except np.linalg.LinAlgError:
            pass  # Ignorer si KDE echoue

    # Ligne verticale pour le prix moyen
    fig.add_vline(
        x=mean_price,
        line_width=2,
        line_dash="dash",
        line_color=PRIMARY,
        annotation_text=f"Moyenne: {mean_price:,.0f}",
        annotation_position="top",
        annotation_font_color=PRIMARY,
    )

    # Ligne verticale pour le prix median
    fig.add_vline(
        x=median_price,
        line_width=2,
        line_dash="dot",
        line_color=ERROR,
        annotation_text=f"Median: {median_price:,.0f}",
        annotation_position="bottom",
        annotation_font_color=ERROR,
    )

    fig.update_layout(
        title=dict(
            text="Distribution des prix des bundles",
            font={"size": 18},
            x=0.5,
        ),
        xaxis=dict(
            title="Prix (FCFA)",
            tickformat=",.0f",
            tickfont={"size": 12},
        ),
        yaxis=dict(
            title="Nombre de bundles",
            tickfont={"size": 12},
        ),
        legend=dict(
            orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5
        ),
        height=400,
        margin=dict(l=60, r=40, t=80, b=80),
        bargap=0.1,
    )
    fig.update_layout(**get_plotly_template()["layout"])
    return fig
