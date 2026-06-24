"""Page de composition du bundle utilisateur."""
import streamlit as st
import math

st.set_page_config(page_title="Bundle Composer", page_icon="📝", layout="wide")

from models.user_request import UserRequest
from utils.profiling import estimate_user_profile

# ---- Custom CSS ----
st.markdown(
    """
    <style>
    .summary-card {
        background-color: #eff6ff;
        border-radius: 10px;
        padding: 1rem;
        border-left: 4px solid #0f4c81;
    }
    .profile-card {
        background-color: #f0fdfa;
        border-radius: 10px;
        padding: 1rem;
        border-left: 4px solid #0d9488;
    }
    .error-box {
        background-color: #fef2f2;
        border-radius: 8px;
        padding: 1rem;
        border-left: 4px solid #ef4444;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("📝 Bundle Composer")
st.markdown("Definissez vos besoins pour trouver le bundle ideal")
st.markdown("---")

# ---- Sidebar: Weight controls ----
st.sidebar.header("⚖️ Poids des criteres")
st.sidebar.markdown("Ajustez l'importance de chaque critere (total = 100%)")

voice_weight = st.sidebar.slider("🎤 Voix", 0, 100, 33, help="Poids pour les minutes d'appel")
sms_weight = st.sidebar.slider("💬 SMS", 0, 100, 33, help="Poids pour le nombre de SMS")
data_weight = st.sidebar.slider("📶 Data", 0, 100, 34, help="Poids pour la data internet")

total_weight = voice_weight + sms_weight + data_weight
st.sidebar.markdown(f"**Total: {total_weight}%**")

if total_weight == 0:
    st.sidebar.error("Le total ne peut pas etre 0!")
elif total_weight != 100:
    st.sidebar.warning(f"Le total est de {total_weight}%. Les poids seront normalises.")

# ---- Main form ----
st.header("📋 Vos besoins")

with st.form("bundle_composer_form"):
    col1, col2 = st.columns(2)

    with col1:
        voice_minutes = st.number_input(
            "🎤 Minutes d'appel",
            min_value=0.0,
            max_value=100000.0,
            value=0.0,
            step=10.0,
            help="Nombre de minutes d'appel dont vous avez besoin par mois",
        )

        sms_count = st.number_input(
            "💬 Nombre de SMS",
            min_value=0.0,
            max_value=100000.0,
            value=0.0,
            step=10.0,
            help="Nombre de SMS dont vous avez besoin par mois",
        )

    with col2:
        data_col1, data_col2 = st.columns([3, 1])
        with data_col1:
            data_value = st.number_input(
                "📶 Volume de Data",
                min_value=0.0,
                max_value=10000.0,
                value=0.0,
                step=0.5,
                help="Volume de data internet dont vous avez besoin",
            )
        with data_col2:
            data_unit = st.selectbox(
                "Unite",
                options=["MB", "GB", "TB"],
                index=1,
                help="Unite de data",
            )

    st.markdown("---")
    submit_col1, submit_col2 = st.columns(2)
    with submit_col1:
        submitted = st.form_submit_button("✅ Composer mon bundle", use_container_width=True, type="primary")
    with submit_col2:
        reset = st.form_submit_button("🔄 Reinitialiser", use_container_width=True)

# ---- Reset handling ----
if reset:
    st.session_state.pop("user_request", None)
    st.session_state.pop("profile", None)
    st.session_state.pop("weights", None)
    st.rerun()

# ---- Form submission ----
if submitted:
    # Calcul de data_mb pour validation
    if data_unit == "MB":
        data_mb = data_value
    elif data_unit == "GB":
        data_mb = data_value * 1024
    else:  # TB
        data_mb = data_value * 1024 * 1024

    errors = []
    if voice_minutes < 0:
        errors.append("Les minutes d'appel doivent etre positives")
    if sms_count < 0:
        errors.append("Le nombre de SMS doit etre positif")
    if data_mb < 0:
        errors.append("La data doit etre positive")
    if voice_minutes == 0 and sms_count == 0 and data_mb == 0:
        errors.append("Au moins un critere doit avoir une valeur superieure a 0")

    if errors:
        for error in errors:
            st.error(f"❌ {error}")
    else:
        # Create user request avec le bon constructeur
        user_request = UserRequest(
            voice_minutes=int(voice_minutes),
            sms_count=int(sms_count),
            data_value=float(data_value),
            data_unit=data_unit,
        )

        # Stocker les poids separement
        weights = {
            "voice": voice_weight / 100,
            "sms": sms_weight / 100,
            "data": data_weight / 100,
        }

        st.session_state["user_request"] = user_request
        st.session_state["weights"] = weights
        st.session_state["profile"] = estimate_user_profile(user_request)
        st.success("✅ Bundle compose avec succes!")

# ---- Dynamic summary ----
if "user_request" in st.session_state:
    st.markdown("---")
    st.header("📊 Resume de votre bundle")

    user_req = st.session_state["user_request"]
    weights = st.session_state.get("weights", {})
    profile = st.session_state.get("profile", {})

    # Summary cards
    s_col1, s_col2, s_col3 = st.columns(3)
    with s_col1:
        st.metric("🎤 Voix", f"{user_req.voice_minutes:,.0f} min")
    with s_col2:
        st.metric("💬 SMS", f"{user_req.sms_count:,.0f}")
    with s_col3:
        st.metric("📶 Data", f"{user_req.data_mb:,.0f} MB")

    # Data conversion details
    st.markdown("**Details de conversion:**")
    conv_col1, conv_col2, conv_col3 = st.columns(3)
    with conv_col1:
        st.write(f"- {user_req.data_mb:,.0f} MB")
    with conv_col2:
        st.write(f"- {user_req.data_gb:.2f} GB")
    with conv_col3:
        st.write(f"- {user_req.data_tb:.4f} TB")

    # Weights summary
    st.markdown("**Poids des criteres:**")
    w_col1, w_col2, w_col3 = st.columns(3)
    with w_col1:
        st.write(f"🎤 Voix: **{weights.get('voice', 0):.0%}**")
    with w_col2:
        st.write(f"💬 SMS: **{weights.get('sms', 0):.0%}**")
    with w_col3:
        st.write(f"📶 Data: **{weights.get('data', 0):.0%}**")

    # Profile estimation
    st.markdown("---")
    st.header("👤 Profil estime")

    if profile:
        p_col1, p_col2 = st.columns(2)
        with p_col1:
            st.markdown(f"**Type:** {profile['type']}")
            st.markdown(f"**Niveau d'usage:** {profile['usage_level']}")
        with p_col2:
            st.markdown(f"**Budget estime:** {profile['budget_hint']}")
            st.info(profile['description'])

    # Action buttons
    st.markdown("---")
    act_col1, act_col2 = st.columns(2)
    with act_col1:
        if st.button("💾 Sauvegarder comme favori", use_container_width=True):
            favorites = st.session_state.get("favorites", [])
            fav_data = {
                "voice_minutes": user_req.voice_minutes,
                "sms_count": user_req.sms_count,
                "data_value": user_req.data_value,
                "data_unit": user_req.data_unit,
            }
            if fav_data not in favorites:
                favorites.append(fav_data)
                st.session_state["favorites"] = favorites
                st.success("Sauvegarde effectuee!")
            else:
                st.info("Deja dans vos favoris")
    with act_col2:
        if st.button("🎯 Voir les recommandations", use_container_width=True, type="primary"):
            st.switch_page("pages/2_Recommendations.py")
