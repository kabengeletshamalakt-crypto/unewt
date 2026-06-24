"""Page d'analytics et de visualisations des bundles."""
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import numpy as np

st.set_page_config(page_title="Analytics", page_icon="📊", layout="wide")

from visualizations.distribution_plot import create_price_distribution
from visualizations.scatter_plot import create_bundle_scatter
from services.bundle_service import BundleService

service = BundleService()

st.title("📊 Analytics")
st.markdown("Analyse complete des bundles disponibles")
st.markdown("---")

bundles = service.load_bundles()

if not bundles:
    st.error("Aucun bundle disponible pour l'analyse.")
    st.stop()

# ---- Filtres interactifs ----
st.sidebar.header("🔍 Filtres")

operators = service.get_providers()
categories = service.get_all_categories()

selected_operators = st.sidebar.multiselect(
    "Operateurs",
    options=operators,
    default=operators,
)
selected_categories = st.sidebar.multiselect(
    "Categories",
    options=categories,
    default=categories,
)

# Price range filter
prices = [b.price for b in bundles]
price_min, price_max = st.sidebar.slider(
    "Fourchette de prix (FCFA)",
    min_value=int(min(prices)),
    max_value=int(max(prices)),
    value=(int(min(prices)), int(max(prices))),
)

# Apply filters
filtered = [
    b for b in bundles
    if b.provider in selected_operators
    and b.category in selected_categories
    and price_min <= b.price <= price_max
]

st.sidebar.markdown(f"**{len(filtered)} bundle(s) selectionne(s)**")

if st.sidebar.button("Reinitialiser les filtres"):
    st.rerun()

st.markdown("---")

# ---- KPIs ----
st.header("📈 Indicateurs cles")

if filtered:
    avg_price = np.mean([b.price for b in filtered])
    med_price = np.median([b.price for b in filtered])
    avg_data = np.mean([b.data_mb / 1024 for b in filtered])
    avg_voice = np.mean([b.voice_minutes for b in filtered])

    kpi_col1, kpi_col2, kpi_col3, kpi_col4, kpi_col5 = st.columns(5)
    with kpi_col1:
        st.metric("Bundles filtres", len(filtered))
    with kpi_col2:
        st.metric("Prix moyen", f"{avg_price:,.0f} FCFA")
    with kpi_col3:
        st.metric("Prix median", f"{med_price:,.0f} FCFA")
    with kpi_col4:
        st.metric("Data moyenne", f"{avg_data:.1f} GB")
    with kpi_col5:
        st.metric("Voix moyenne", f"{avg_voice:,.0f} min")
else:
    st.warning("Aucun bundle ne correspond aux filtres selectionnes.")
    st.stop()

st.markdown("---")

# ---- Distribution des prix ----
st.subheader("💰 Distribution des prix")
fig_price = create_price_distribution(filtered)
st.plotly_chart(fig_price, use_container_width=True)

st.markdown("---")

# ---- Deux colonnes: Pie + Bar ----
fig_col1, fig_col2 = st.columns(2)

with fig_col1:
    st.subheader("📂 Distribution par categorie")
    cat_counts = {}
    for b in filtered:
        cat_counts[b.category] = cat_counts.get(b.category, 0) + 1
    cat_labels = list(cat_counts.keys())
    cat_values = list(cat_counts.values())

    fig_pie = go.Figure(
        data=[
            go.Pie(
                labels=cat_labels,
                values=cat_values,
                hole=0.4,
                textinfo="label+percent",
                textfont_size=12,
            )
        ]
    )
    fig_pie.update_layout(
        template="plotly_white",
        height=400,
        margin=dict(l=20, r=20, t=50, b=20),
        showlegend=False,
    )
    st.plotly_chart(fig_pie, use_container_width=True)

with fig_col2:
    st.subheader("🏢 Distribution par operateur")
    op_counts = {}
    for b in filtered:
        op_counts[b.provider] = op_counts.get(b.provider, 0) + 1
    op_labels = list(op_counts.keys())
    op_values = list(op_counts.values())

    colors = px.colors.qualitative.Bold[:len(op_labels)]
    fig_bar = go.Figure(
        data=[
            go.Bar(
                x=op_labels,
                y=op_values,
                marker_color=colors,
                text=op_values,
                textposition="auto",
            )
        ]
    )
    fig_bar.update_layout(
        xaxis_title="Operateur",
        yaxis_title="Nombre de bundles",
        template="plotly_white",
        height=400,
        margin=dict(l=40, r=20, t=50, b=60),
    )
    st.plotly_chart(fig_bar, use_container_width=True)

st.markdown("---")

# ---- Scatter plot ----
st.subheader("🗺️ Explorer les bundles (Data vs Voix)")

# Highlight recommended bundles if available
highlight_ids = []
if "user_request" in st.session_state:
    from services.recommendation_service import RecommendationService
    user_req = st.session_state["user_request"]
    all_bundles = service.load_bundles()
    rec_svc = RecommendationService(bundle_service=service)
    recs = rec_svc.get_recommendations(user_req, top_k=3)
    highlight_ids = [r.bundle.id for r in recs]

fig_scatter = create_bundle_scatter(filtered, highlight=highlight_ids)
st.plotly_chart(fig_scatter, use_container_width=True)

st.markdown("---")

# ---- Data Table ----
st.subheader("📋 Tableau complet des bundles")

table_data = []
for b in filtered:
    data_gb = b.data_mb / 1024
    table_data.append({
        "ID": b.id,
        "Nom": b.name,
        "Operateur": b.provider,
        "Categorie": b.category,
        "Prix (FCFA)": f"{b.price:,.0f}",
        "Voix (min)": f"{b.voice_minutes:,.0f}",
        "SMS": f"{b.sms_count:,.0f}",
        "Data (GB)": f"{data_gb:.1f}",
        "Prix/GB": f"{b.price / data_gb:,.0f}" if data_gb > 0 else "N/A",
        "Prix/min": f"{b.price / b.voice_minutes:.2f}" if b.voice_minutes > 0 else "N/A",
    })

import pandas as pd
df = pd.DataFrame(table_data)
st.dataframe(df, use_container_width=True, hide_index=True)

# ---- Export ----
st.markdown("---")
csv = df.to_csv(index=False).encode("utf-8")
exp_col1, exp_col2 = st.columns(2)
with exp_col1:
    st.download_button(
        label="📥 Exporter les filtres en CSV",
        data=csv,
        file_name="bundles_filtres.csv",
        mime="text/csv",
        use_container_width=True,
    )
with exp_col2:
    if st.button("🎯 Voir les recommandations", use_container_width=True, type="primary"):
        st.switch_page("pages/2_Recommendations.py")
