"""Page de details d'un bundle specifique."""
import streamlit as st

st.set_page_config(page_title="Bundle Details", page_icon="📋", layout="wide")

from visualizations.radar_chart import create_radar_chart
from services.bundle_service import BundleService

service = BundleService()

st.title("📋 Details du Bundle")
st.markdown("---")

# Get bundle ID from query params or session state
bundle_id = None

# Try query params first
if hasattr(st, "query_params"):
    qp = st.query_params
    if "bundle_id" in qp:
        try:
            bundle_id = int(qp["bundle_id"])
        except (ValueError, TypeError):
            pass

# Fallback to session state
if bundle_id is None:
    bundle_id = st.session_state.get("selected_bundle_id")

if bundle_id is None:
    st.warning("⚠️ Aucun bundle selectionne")
    st.info("Selectionnez un bundle depuis la page Recommendations ou Analytics.")

    # Bundle selector
    bundles = service.load_bundles()
    selected = st.selectbox(
        "Choisir un bundle",
        options=bundles,
        format_func=lambda b: f"{b.name} ({b.provider}) - {b.price:,.0f} FCFA",
    )
    if selected:
        bundle_id = selected.id
        st.session_state["selected_bundle_id"] = bundle_id
        st.rerun()
    st.stop()

bundle = service.get_bundle_by_id(bundle_id)
if bundle is None:
    st.error(f"Bundle #{bundle_id} introuvable.")
    st.stop()

# ---- Bundle Header ----
st.header(f"📡 {bundle.name}")

header_col1, header_col2, header_col3, header_col4 = st.columns(4)
with header_col1:
    st.metric("Prix", f"{bundle.price:,.0f} FCFA")
with header_col2:
    st.metric("Operateur", bundle.provider)
with header_col3:
    st.metric("Categorie", bundle.category)
with header_col4:
    st.metric("Popularite", f"{bundle.popularity_score:.0f}")

if bundle.description:
    st.markdown(f"*{bundle.description}*")

st.markdown("---")

# ---- Bundle Details ----
st.subheader("📊 Specifications")
spec_col1, spec_col2, spec_col3 = st.columns(3)
with spec_col1:
    st.markdown("**Voix**")
    st.write(f"Minutes incluses: {bundle.voice_minutes:,.0f}")
    if bundle.voice_minutes > 0:
        st.write(f"Prix/min: {bundle.price / bundle.voice_minutes:.2f} FCFA")
    else:
        st.write("Prix/min: N/A")

with spec_col2:
    st.markdown("**SMS**")
    st.write(f"SMS inclus: {bundle.sms_count:,.0f}")
    if bundle.sms_count > 0:
        st.write(f"Prix/SMS: {bundle.price / bundle.sms_count:.2f} FCFA")
    else:
        st.write("Prix/SMS: N/A")

with spec_col3:
    data_gb = bundle.data_mb / 1024
    st.markdown("**Data**")
    st.write(f"Data: {data_gb:.1f} GB ({bundle.data_mb:,.0f} MB)")
    if data_gb > 0:
        st.write(f"Prix/GB: {bundle.price / data_gb:,.0f} FCFA")
    else:
        st.write("Prix/GB: N/A")

st.markdown("---")

# ---- Comparison with user request ----
if "user_request" in st.session_state:
    st.subheader("🔄 Comparaison avec votre demande")
    user_request = st.session_state["user_request"]

    comp_col1, comp_col2 = st.columns(2)
    with comp_col1:
        fig_radar = create_radar_chart(user_request, bundle)
        st.plotly_chart(fig_radar, use_container_width=True)

    with comp_col2:
        st.markdown("**Votre demande vs ce bundle:**")

        dv = bundle.voice_minutes - user_request.voice_minutes
        ds = bundle.sms_count - user_request.sms_count
        dd_gb = (bundle.data_mb - user_request.data_mb) / 1024

        st.markdown(
            f"🎤 Voix: Vous **{user_request.voice_minutes:,.0f}** | Bundle **{bundle.voice_minutes:,.0f}** "
            f"<span style='color:{'green' if dv >= 0 else 'orange'}'>({'+' if dv >= 0 else ''}{dv:,.0f})</span>",
            unsafe_allow_html=True,
        )
        st.markdown(
            f"💬 SMS: Vous **{user_request.sms_count:,.0f}** | Bundle **{bundle.sms_count:,.0f}** "
            f"<span style='color:{'green' if ds >= 0 else 'orange'}'>({'+' if ds >= 0 else ''}{ds:,.0f})</span>",
            unsafe_allow_html=True,
        )
        st.markdown(
            f"📶 Data: Vous **{user_request.data_mb:,.0f} MB** | Bundle **{bundle.data_mb / 1024:.1f} GB** "
            f"<span style='color:{'green' if dd_gb >= 0 else 'orange'}'>({'+' if dd_gb >= 0 else ''}{dd_gb:.1f} GB)</span>",
            unsafe_allow_html=True,
        )

        # Quick metrics
        st.markdown("---")
        st.markdown("**Rapport qualite/prix:**")
        if data_gb > 0:
            st.write(f"Prix par GB: **{bundle.price / data_gb:,.0f} FCFA**")
        if bundle.voice_minutes > 0:
            st.write(f"Prix par minute: **{bundle.price / bundle.voice_minutes:.2f} FCFA**")
else:
    st.info("📝 Composez votre bundle pour voir la comparaison.")

st.markdown("---")

# ---- Similar Bundles ----
st.subheader("🔗 Bundles similaires")
# Afficher les bundles de la meme categorie comme "similaires"
all_bundles = service.load_bundles()
similar = [b for b in all_bundles if b.category == bundle.category and b.id != bundle.id][:5]
if similar:
    sim_cols = st.columns(min(3, len(similar)))
    for idx, sim in enumerate(similar[:3]):
        with sim_cols[idx]:
            st.markdown(f"**{sim.name}**")
            st.write(f"{sim.provider} | {sim.price:,.0f} FCFA")
            st.write(f"🎤 {sim.voice_minutes:,.0f} min")
            st.write(f"💬 {sim.sms_count:,.0f} SMS")
            st.write(f"📶 {sim.data_mb / 1024:.1f} GB")
            if st.button(f"Voir details", key=f"sim_{sim.id}"):
                st.session_state["selected_bundle_id"] = sim.id
                st.rerun()
else:
    st.write("Aucun bundle similaire trouve.")

# ---- Navigation ----
st.markdown("---")
nav_col1, nav_col2 = st.columns(2)
with nav_col1:
    if st.button("← Retour aux recommandations", use_container_width=True):
        st.switch_page("pages/2_Recommendations.py")
with nav_col2:
    if st.button("📊 Voir Analytics", use_container_width=True):
        st.switch_page("pages/4_Analytics.py")
