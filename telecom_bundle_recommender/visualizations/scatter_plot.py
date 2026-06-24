"""Scatter plot visualization for bundle exploration."""
import plotly.graph_objects as go
import numpy as np

from visualizations.theme import CHART_COLORS, PRIMARY, get_plotly_template


def create_bundle_scatter(
    bundles: list,
    highlight: list | None = None,
) -> go.Figure:
    """
    Nuage de points: X=data (GB), Y=voix (minutes).

    Taille des points = SMS/100.
    Couleur = prix (colorscale Viridis).
    Highlight les bundles recommandes avec bordure rouge.

    Args:
        bundles: List of bundle objects with data_mb, voice_minutes,
                 sms_count, price, name.
        highlight: Optional list of bundle IDs or names to highlight.

    Returns:
        plotly.graph_objects.Figure: Scatter plot figure.
    """
    if not bundles:
        fig = go.Figure()
        fig.update_layout(
            title="Aucun bundle a afficher",
            template="plotly_white",
            height=550,
        )
        return fig

    highlight = highlight or []

    # Extraire les donnees
    data_gb = [float(b.data_mb) / 1024.0 for b in bundles]
    voice_min = [float(b.voice_minutes) for b in bundles]
    sms_counts = [float(b.sms_count) for b in bundles]
    prices = [float(b.price) for b in bundles]
    names = [b.name for b in bundles]
    bundle_ids = [getattr(b, "id", i) for i, b in enumerate(bundles)]

    # Taille des points (min 8, max 40)
    sizes = [max(8, min(40, s / 100 + 8)) for s in sms_counts]

    # Couleurs et contours pour le highlight
    line_colors = []
    line_widths = []
    for bid in bundle_ids:
        if bid in highlight:
            line_colors.append(PRIMARY)
            line_widths.append(3)
        else:
            line_colors.append("rgba(0,0,0,0.3)")
            line_widths.append(1)

    # Opacite: recommandes = 1.0, autres = 0.65
    opacities = [1.0 if bid in highlight else 0.65 for bid in bundle_ids]

    fig = go.Figure()

    for i in range(len(bundles)):
        fig.add_trace(
            go.Scatter(
                x=[data_gb[i]],
                y=[voice_min[i]],
                mode="markers",
                name=names[i],
                showlegend=False,
                marker=dict(
                    size=[sizes[i]],
                    color=[prices[i]],
                    colorscale="Viridis",
                    colorbar=dict(
                        title="Prix (FCFA)",
                        titleside="right",
                        tickfont={"size": 11},
                    )
                    if i == 0
                    else dict(),
                    cmin=min(prices),
                    cmax=max(prices),
                    line=dict(color=line_colors[i], width=line_widths[i]),
                    opacity=opacities[i],
                ),
                hovertemplate=(
                    f"<b>{names[i]}</b><br>"
                    f"Data: {data_gb[i]:.1f} GB<br>"
                    f"Voix: {voice_min[i]:,.0f} min<br>"
                    f"SMS: {sms_counts[i]:,.0f}<br>"
                    f"Prix: {prices[i]:,.0f} FCFA"
                    f"{'<br><span style=\"color:' + PRIMARY + '\">&#9733; Recommande</span>' if bundle_ids[i] in highlight else ''}"
                    "<extra></extra>"
                ),
            )
        )

    fig.update_layout(
        title=dict(
            text="Explorer les bundles: Data vs Voix (taille = SMS, couleur = Prix)",
            font={"size": 16},
            x=0.5,
        ),
        xaxis=dict(
            title="Data (GB)",
            tickfont={"size": 12},
        ),
        yaxis=dict(
            title="Voix (minutes)",
            tickfont={"size": 12},
        ),
        height=550,
        margin=dict(l=60, r=40, t=80, b=60),
    )
    fig.update_layout(**get_plotly_template()["layout"])
    return fig
