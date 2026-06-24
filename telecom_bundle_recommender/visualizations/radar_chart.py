"""Radar chart visualization for comparing user needs vs bundle offerings."""
import plotly.graph_objects as go

from visualizations.theme import PRIMARY, SECONDARY, color_with_alpha, get_plotly_template


def create_radar_chart(
    user_request,
    bundle,
    primary_color: str = PRIMARY,
    secondary_color: str = SECONDARY,
) -> go.Figure:
    """
    Radar chart comparant les besoins utilisateur vs un bundle.

    3 axes: Voix, SMS, Data (normalises 0-100 pour lisibilite)

    Args:
        user_request: User request object with voice_minutes, sms_count, data_mb.
        bundle: Bundle object with voice_minutes, sms_count, data_mb, name.
        primary_color: Color for the user request trace.
        secondary_color: Color for the bundle trace.

    Returns:
        plotly.graph_objects.Figure: Radar chart figure.
    """
    categories = ["Voix (minutes)", "SMS", "Data (GB)"]

    user_values = [
        float(user_request.voice_minutes),
        float(user_request.sms_count),
        float(user_request.data_mb) / 1024.0,  # en GB
    ]
    bundle_values = [
        float(bundle.voice_minutes),
        float(bundle.sms_count),
        float(bundle.data_mb) / 1024.0,
    ]

    # Normaliser par le max entre user et bundle pour chaque dimension
    max_vals = [max(u, b) for u, b in zip(user_values, bundle_values)]
    max_vals = [m if m > 0 else 1.0 for m in max_vals]

    user_norm = [u / m * 100 for u, m in zip(user_values, max_vals)]
    bundle_norm = [b / m * 100 for b, m in zip(bundle_values, max_vals)]

    fig = go.Figure()

    fig.add_trace(
        go.Scatterpolar(
            r=user_norm + [user_norm[0]],
            theta=categories + [categories[0]],
            fill="toself",
            name="Votre besoin",
            line_color=primary_color,
            fillcolor=color_with_alpha(PRIMARY, 0.2),
            hovertemplate="<b>%{theta}</b><br>Valeur: %{customdata:.1f}<extra></extra>",
            customdata=user_values + [user_values[0]],
        )
    )

    fig.add_trace(
        go.Scatterpolar(
            r=bundle_norm + [bundle_norm[0]],
            theta=categories + [categories[0]],
            fill="toself",
            name=bundle.name,
            line_color=secondary_color,
            fillcolor=color_with_alpha(SECONDARY, 0.2),
            hovertemplate="<b>%{theta}</b><br>Valeur: %{customdata:.1f}<extra></extra>",
            customdata=bundle_values + [bundle_values[0]],
        )
    )

    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 110], tickfont={"size": 12}),
            angularaxis=dict(tickfont={"size": 14}),
        ),
        showlegend=True,
        legend=dict(
            orientation="h", yanchor="bottom", y=-0.15, xanchor="center", x=0.5
        ),
        title=dict(
            text="Comparaison: Votre besoin vs Bundle recommande",
            font={"size": 18},
            x=0.5,
        ),
        height=450,
        margin=dict(l=80, r=80, t=80, b=60),
    )
    fig.update_layout(**get_plotly_template()["layout"])
    return fig
