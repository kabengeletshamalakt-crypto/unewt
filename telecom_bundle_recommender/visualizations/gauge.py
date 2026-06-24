"""Gauge chart visualization for similarity score display."""
import plotly.graph_objects as go

from visualizations.theme import (
    PRIMARY,
    SUCCESS,
    WARNING,
    ERROR,
    SURFACE,
    TEXT_PRIMARY,
    BORDER,
    color_with_alpha,
    get_plotly_template,
)


def create_similarity_gauge(score: float, title: str = "Score de correspondance") -> go.Figure:
    """
    Jauge 0-100 avec zones colorees :
    - Rouge: 0-40 (Faible)
    - Orange: 40-70 (Moyen)
    - Vert: 70-100 (Excellent)

    Args:
        score: Score value between 0 and 100.
        title: Title displayed above the gauge.

    Returns:
        plotly.graph_objects.Figure: Gauge chart figure.
    """
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            title={"text": title, "font": {"size": 20}},
            number={"suffix": "%", "font": {"size": 36}},
            gauge={
                "axis": {"range": [0, 100], "tickwidth": 1},
                "bar": {"color": PRIMARY},
                "bgcolor": SURFACE,
                "borderwidth": 2,
                "bordercolor": BORDER,
                "steps": [
                    {"range": [0, 40], "color": color_with_alpha(ERROR, 0.15)},
                    {"range": [40, 70], "color": color_with_alpha(WARNING, 0.15)},
                    {"range": [70, 100], "color": color_with_alpha(SUCCESS, 0.15)},
                ],
                "threshold": {
                    "line": {"color": ERROR, "width": 4},
                    "thickness": 0.75,
                    "value": score,
                },
            },
        )
    )
    fig.update_layout(height=350)
    fig.update_layout(**get_plotly_template()["layout"])
    return fig
