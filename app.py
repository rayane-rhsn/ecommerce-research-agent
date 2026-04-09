import streamlit as st
import time
from main import start

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="E-commerce AI Analyst",
    page_icon="📊",
    layout="wide"
)

# ------------------ CUSTOM CSS ------------------
st.markdown("""
<style>
.big-title {
    font-size: 42px;
    font-weight: 700;
}
.section {
    margin-top: 30px;
}
.tag {
    display: inline-block;
    padding: 6px 12px;
    margin: 5px;
    border-radius: 20px;
    background: #222;
    color: #fff;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)

# ------------------ HEADER ------------------
st.markdown('<div class="big-title">🚀 E-commerce AI Analyst</div>', unsafe_allow_html=True)
st.caption("Find profitable niches, analyze pricing, and detect market gaps automatically")

# ------------------ SIDEBAR ------------------
with st.sidebar:
    st.header("⚙️ Settings")
    detailed_mode = st.toggle("Detailed Analysis", value=True)
    auto_run = st.toggle("Auto Run Pipeline", value=True)

# ------------------ INPUT ------------------
st.subheader("🔎 Enter your niche")
niche = st.text_input("Example: 'fitness accessories', 'pet gadgets'")

run_btn = st.button("Analyze Niche")

# ------------------ PROGRESS PIPELINE ------------------
def run_pipeline(niche):
    with st.spinner("🔍 Running AI pipeline... this may take a few minutes"):
        result = start.invoke({
            "niche": niche,
            "niches": None,
            "listing_scraper": [],
            "price_analysis": [],
            "gap_analysis": [],
            "report": None
        })
    return result

# ------------------ RUN ------------------
if run_btn and niche:

    data = run_pipeline(niche)
    st.divider()

    # ------------------ METRICS ------------------
    st.markdown("### 📊 Key Metrics")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Competition Level", data["niches"].competition_level)
    with col2:
        st.metric("Demand Level", data["niches"].demand_level)
    with col3:
        st.metric("Products Found", len(data["niches"].products))

    # ------------------ PRODUCTS ------------------
    st.markdown("### 🛒 Products")
    products_html = "".join([f'<span class="tag">{p}</span>' for p in data["niches"].products])
    st.markdown(products_html, unsafe_allow_html=True)

    # ------------------ PRICING ------------------
    st.markdown("### 💰 Pricing Analysis")
    col4, col5, col6 = st.columns(3)

    with col4:
        st.metric("Min Price", f"${data['price_analysis'][0].min_price}")
    with col5:
        st.metric("Avg Price", f"${data['price_analysis'][0].average_price}")
    with col6:
        st.metric("Max Price", f"${data['price_analysis'][0].max_price}")

    # ------------------ GAPS ------------------
    st.markdown("### 📉 Market Gaps")
    for gap in data["gap_analysis"]:
        st.warning(f"{gap.description}\n\n💡 {gap.recommended_strategy}")

    # ------------------ REPORT ------------------
    st.markdown("### 📝 Full Report")
    with st.expander("View full analysis report", expanded=False):
        st.write(data["report"].report)

# ------------------ EMPTY STATE ------------------
if not niche:
    st.info("Enter a niche to start analysis")
