"""Page d'affichage des recommandations de bundles."""
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Recommendations", page_icon="🎯", layout="wide")

from visualizations.radar_chart import create_radar_chart
from visualizations.bar_chart import create_comparison_bar_chart
from visualizations.gauge import create_similarity_gauge
from visualizations.heatmap import create_proximity_heatmap
from visualizations.theme import CHART_COLORS, get_plotly_template
from services.bundle_service import BundleService
from services.recommendation_service import RecommendationService

bundle_service = BundleService()
rec_service = RecommendationService(bundle_service=bundle_service)

st.title("🎯 Recommendations")
st.markdown("Decouvrez les bundles les plus adaptes a vos besoins")
st.markdown("---")

# Check if user request exists
if "user_request" not in st.session_state:
    st.warning("⚠️ Vous devez d'abord composer votre bundle!")
    st.info("Allez sur la page **Bundle Composer** pour definir vos besoins.")
    if st.button("📝 Composer mon bundle", use_container_width=True):
        st.switch_page("pages/1_Bundle_Composer.py")
    st.stop()

user_request = st.session_state["user_request"]
bundles = bundle_service.load_bundles()
results = rec_service.get_recommendations(user_request, top_k=10)

if not results:
    st.error("Aucune recommandation disponible. Verifiez les donnees des bundles.")
    st.stop()

# ---- Top Recommendation ----
st.header("🏆 Meilleure recommandation")
top_result = results[0]

with st.container():
    top_col1, top_col2 = st.columns([2, 1])
    with top_col1:
        st.subheader(f"📡 {top_result.bundle.name}")
        info_col1, info_col2, info_col3 = st.columns(3)
        with info_col1:
            st.markdown(f"**Prix:** {top_result.bundle.price:,.0f} FCFA")
        with info_col2:
            st.markdown(f"**Categorie:** {top_result.bundle.category}")
        with info_col3:
            st.markdown(f"**Operateur:** {top_result.bundle.provider}")

        st.markdown(f"**Categorie:** {top_result.bundle.category}")
        if top_result.bundle.description:
            st.markdown(f"*{top_result.bundle.description}*")

        # Details
        detail_col1, detail_col2, detail_col3 = st.columns(3)
        with detail_col1:
            st.metric("Voix", f"{top_result.bundle.voice_minutes:,.0f} min")
        with detail_col2:
            st.metric("SMS", f"{top_result.bundle.sms_count:,.0f}")
        with detail_col3:
            st.metric("Data", f"{top_result.bundle.data_mb / 1024:.1f} GB")

    with top_col2:
        score = min(100, max(0, top_result.overall_score * 100))
        fig = create_similarity_gauge(score, title="Score de correspondance")
        st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# ---- Radar chart for top recommendation ----
st.subheader("📊 Comparaison detaillee")
radar_col1, radar_col2 = st.columns([3, 2])
with radar_col1:
    fig_radar = create_radar_chart(user_request, top_result.bundle)
    st.plotly_chart(fig_radar, use_container_width=True)
with radar_col2:
    st.markdown("**Votre demande:**")
    st.write(f"🎤 Voix: {user_request.voice_minutes:,.0f} min")
    st.write(f"💬 SMS: {user_request.sms_count:,.0f}")
    st.write(f"📶 Data: {user_request.data_mb:,.0f} MB")
    st.markdown("---")
    st.markdown("**Bundle recommande:**")
    st.write(f"🎤 Voix: {top_result.bundle.voice_minutes:,.0f} min")
    st.write(f"💬 SMS: {top_result.bundle.sms_count:,.0f}")
    st.write(f"📶 Data: {top_result.bundle.data_mb / 1024:.1f} GB")

    st.markdown("---")
    st.markdown("**Ecarts:**")
    dv = top_result.delta_voice
    ds = top_result.delta_sms
    dd_mb = top_result.delta_data_mb
    dd_gb = dd_mb / 1024
    voice_color = "green" if dv >= 0 else "orange"
    sms_color = "green" if ds >= 0 else "orange"
    data_color = "green" if dd_mb >= 0 else "orange"
    st.markdown(f"<span style='color:{voice_color}'>🎤 Voix: {'+' if dv >= 0 else ''}{dv:,.0f} min</span>", unsafe_allow_html=True)
    st.markdown(f"<span style='color:{sms_color}'>💬 SMS: {'+' if ds >= 0 else ''}{ds:,.0f}</span>", unsafe_allow_html=True)
    st.markdown(f"<span style='color:{data_color}'>📶 Data: {'+' if dd_gb >= 0 else ''}{dd_gb:.1f} GB</span>", unsafe_allow_html=True)

st.markdown("---")

# ---- Top 5 Table ----
st.header("📋 Top 5 des recommandations")
top5 = results[:5]

# Build table data
table_data = []
for i, r in enumerate(top5, 1):
    table_data.append({
        "Rang": i,
        "Bundle": r.bundle.name,
        "Operateur": r.bundle.provider,
        "Categorie": r.bundle.category,
        "Prix (FCFA)": f"{r.bundle.price:,.0f}",
        "Voix (min)": f"{r.bundle.voice_minutes:,.0f}",
        "SMS": f"{r.bundle.sms_count:,.0f}",
        "Data (GB)": f"{r.bundle.data_mb / 1024:.1f}",
        "Score": f"{r.overall_score * 100:.1f}%",
        "Cosine": f"{r.cosine_similarity * 100:.1f}%",
        "Euclidean": f"{r.euclidean_distance:.3f}",
        "Manhattan": f"{r.manhattan_distance:.1f}",
    })

df = pd.DataFrame(table_data)
st.dataframe(df, use_container_width=True, hide_index=True)

# ---- Ecarts detailles ----
st.subheader("📊 Ecarts avec votre demande")
gap_data = []
for i, r in enumerate(top5, 1):
    dv = r.bundle.voice_minutes - user_request.voice_minutes
    ds = r.bundle.sms_count - user_request.sms_count
    dd = (r.bundle.data_mb - user_request.data_mb) / 1024
    gap_data.append({
        "Rang": i,
        "Bundle": r.bundle.name,
        "Δ Voix (min)": f"{'+' if dv >= 0 else ''}{dv:,.0f}",
        "Δ SMS": f"{'+' if ds >= 0 else ''}{ds:,.0f}",
        "Δ Data (GB)": f"{'+' if dd >= 0 else ''}{dd:.1f}",
    })

gap_df = pd.DataFrame(gap_data)

# Color styling helper
def color_delta(val):
    try:
        num = float(val.replace("+", ""))
        if num >= 0:
            return "color: green;"
        else:
            return "color: orange;"
    except (ValueError, AttributeError):
        return ""

styled_gap = gap_df.style.map(color_delta, subset=["Δ Voix (min)", "Δ SMS", "Δ Data (GB)"])
st.dataframe(styled_gap, use_container_width=True, hide_index=True)

st.markdown("---")

# ---- Visualizations ----
st.header("📈 Visualisations comparees")

viz_tab1, viz_tab2, viz_tab3 = st.tabs(["Bar Chart", "Heatmap", "Toutes les metriques"])

with viz_tab1:
    fig_bar = create_comparison_bar_chart(results)
    st.plotly_chart(fig_bar, use_container_width=True)

with viz_tab2:
    fig_heatmap = create_proximity_heatmap(user_request, results)
    st.plotly_chart(fig_heatmap, use_container_width=True)

with viz_tab3:
    met_col1, met_col2 = st.columns(2)
    with met_col1:
        # Euclidean distances
        eucl_data = [(r.bundle.name, r.euclidean_distance) for r in top5]
        import plotly.graph_objects as go
        fig_e = go.Figure(go.Bar(
            x=[x for x, _ in eucl_data],
            y=[y for _, y in eucl_data],
            marker_color=CHART_COLORS[0],
            name="Euclidean",
        ))
        fig_e.update_layout(
            title="Distance Euclidean (plus petit = mieux)",
            height=300,
        )
        fig_e.update_layout(**get_plotly_template()["layout"])
        st.plotly_chart(fig_e, use_container_width=True)
    with met_col2:
        # Cosine similarities
        cos_data = [(r.bundle.name, r.cosine_similarity) for r in top5]
        fig_c = go.Figure(go.Bar(
            x=[x for x, _ in cos_data],
            y=[y for _, y in cos_data],
            marker_color=CHART_COLORS[2],
            name="Cosine",
        ))
        fig_c.update_layout(
            title="Similarite Cosine (plus grand = mieux)",
            height=300,
        )
        fig_c.update_layout(**get_plotly_template()["layout"])
        st.plotly_chart(fig_c, use_container_width=True)

st.markdown("---")

# ---- Actions ----
st.header("💾 Actions")
act_col1, act_col2 = st.columns(2)

with act_col1:
    if st.button("💾 Sauvegarder comme favori", use_container_width=True):
        favorites = st.session_state.get("favorites", [])
        fav_entry = {
            "top_bundle": top_result.bundle.name,
            "score": top_result.overall_score,
        }
        favorites.append(fav_entry)
        st.session_state["favorites"] = favorites
        st.success("Favori sauvegarde!")

with act_col2:
    # Export CSV
    csv_data = []
    for r in results:
        csv_data.append({
            "rank": len(csv_data) + 1,
            "bundle_name": r.bundle.name,
            "operator": r.bundle.provider,
            "category": r.bundle.category,
            "price": r.bundle.price,
            "voice_minutes": r.bundle.voice_minutes,
            "sms_count": r.bundle.sms_count,
            "data_mb": r.bundle.data_mb,
            "data_gb": round(r.bundle.data_mb / 1024, 2),
            "euclidean_distance": round(r.euclidean_distance, 2),
            "manhattan_distance": round(r.manhattan_distance, 2),
            "cosine_similarity": round(r.cosine_similarity, 4),
            "weighted_score": round(r.weighted_score, 2),
            "overall_score": round(r.overall_score, 2),
        })
    df_export = pd.DataFrame(csv_data)
    csv = df_export.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Exporter en CSV",
        data=csv,
        file_name="recommandations_bundles.csv",
        mime="text/csv",
        use_container_width=True,
    )
