"""Point d'entree principal de l'application Telecom Bundle Recommender."""
import streamlit as st
from services.bundle_service import BundleService

st.set_page_config(
    page_title="Bundle Recommender",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Initialize service
service = BundleService()

# ---- Custom CSS for cards ----
st.markdown(
    """
    <style>
    .nav-card {
        background-color: #f1f5f9;
        border-radius: 12px;
        padding: 1.5rem;
        border-left: 4px solid #0f4c81;
        margin-bottom: 1rem;
    }
    .nav-card-success {
        background-color: #f0fdfa;
        border-radius: 12px;
        padding: 1.5rem;
        border-left: 4px solid #0d9488;
        margin-bottom: 1rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #0f4c81 0%, #1a6fa6 100%);
        border-radius: 12px;
        padding: 1.2rem;
        color: white;
        text-align: center;
    }
    .metric-card h3 {
        margin: 0;
        font-size: 2rem;
        font-weight: bold;
    }
    .metric-card p {
        margin: 0;
        opacity: 0.9;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---- Header ----
st.title("📡 Telecom Bundle Recommender")
st.markdown("Trouvez le bundle parfait grace a notre moteur de recommandation intelligent")
st.markdown("---")

# ---- Key Metrics ----
bundles = service.load_bundles()
categories = service.get_all_categories()
operators = service.get_providers()

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Bundles disponibles", f"{len(bundles)}+")
with col2:
    st.metric("Operateurs", f"{len(operators)}")
with col3:
    st.metric("Categories", f"{len(categories)}")
with col4:
    st.metric("Algorithmes", "5")

st.markdown("---")

# ---- Description ----
st.header("🎯 Composez votre bundle ideal")
st.write("""
Cette application vous aide a trouver le bundle telecom qui correspond le mieux a vos besoins.

**Comment ca marche:**
1. **Composez** votre bundle ideal en indiquant vos besoins en voix, SMS et data
2. **Laissez notre moteur d'IA** analyser et comparer avec tous les bundles disponibles
3. **Comparez** les recommandations avec des visualisations interactives
4. **Choisissez** le bundle parfait pour vous!
""")

# ---- Navigation cards ----
st.subheader("🚀 Commencez")
col1, col2 = st.columns(2)
with col1:
    st.info("**📝 Etape 1:** Composez votre bundle → **Page: Bundle Composer**")
    if st.button("📝 Composer mon bundle", use_container_width=True):
        st.switch_page("pages/1_Bundle_Composer.py")

with col2:
    st.success("**🎯 Etape 2:** Decouvrez les recommandations → **Page: Recommendations**")
    if st.button("🎯 Voir les recommandations", use_container_width=True):
        st.switch_page("pages/2_Recommendations.py")

st.markdown("---")

# ---- Quick stats ----
st.subheader("📊 Apercu des bundles disponibles")

stat_col1, stat_col2 = st.columns(2)

with stat_col1:
    # Distribution by operator
    op_counts = {}
    for b in bundles:
        op_counts[b.provider] = op_counts.get(b.provider, 0) + 1
    op_data = sorted(op_counts.items(), key=lambda x: x[1], reverse=True)

    import plotly.graph_objects as go
    fig = go.Figure(
        data=[
            go.Bar(
                x=[op for op, _ in op_data],
                y=[count for _, count in op_data],
                marker_color=["#0f4c81", "#e86a56", "#0d9488", "#f59e0b", "#8b5cf6"],
            )
        ]
    )
    fig.update_layout(
        title="Bundles par operateur",
        template="plotly_white",
        height=300,
        margin=dict(l=40, r=20, t=50, b=40),
    )
    st.plotly_chart(fig, use_container_width=True)

with stat_col2:
    # Distribution by category
    cat_counts = {}
    for b in bundles:
        cat_counts[b.category] = cat_counts.get(b.category, 0) + 1
    cat_data = sorted(cat_counts.items(), key=lambda x: x[1], reverse=True)

    fig2 = go.Figure(
        data=[
            go.Pie(
                labels=[cat for cat, _ in cat_data],
                values=[count for _, count in cat_data],
                hole=0.4,
            )
        ]
    )
    fig2.update_layout(
        title="Bundles par categorie",
        template="plotly_white",
        height=300,
        margin=dict(l=20, r=20, t=50, b=20),
    )
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")
st.caption(
    "Powered by Streamlit | Algorithmes: KNN, Cosine, Euclidean, Manhattan, Score Pondere"
)
