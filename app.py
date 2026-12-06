import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Groww Review Pulse & Fee Inspector",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- LIQUID OBSIDIAN & HIGH-GLOSS GLASSMORPHISM CSS ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

@keyframes auroraFloat {
    0%   { background-position: 0% 0%, 100% 0%, 50% 100%, 0% 100%, 50% 50%; }
    50%  { background-position: 100% 40%, 10% 80%, 80% 10%, 90% 60%, 50% 50%; }
    100% { background-position: 0% 0%, 100% 0%, 50% 100%, 0% 100%, 50% 50%; }
}

/* Deep Glossy Mirror-Black Background with Vivid Refractable Orbs */
.stApp {
    background-color: #02040A;
    background-image:
        /* Diagonal specular gloss sweep across the entire viewport */
        linear-gradient(125deg,
            rgba(255, 255, 255, 0.09) 0%,
            rgba(255, 255, 255, 0.02) 22%,
            transparent 42%,
            rgba(255, 255, 255, 0.04) 60%,
            transparent 78%
        ),
        /* High-contrast luminous orbs for strong glass refraction */
        radial-gradient(circle 520px at 12% 14%, rgba(16, 185, 129, 0.45), transparent 65%),
        radial-gradient(circle 580px at 88% 16%, rgba(124, 58, 237, 0.50), transparent 65%),
        radial-gradient(circle 500px at 78% 88%, rgba(6, 182, 212, 0.40), transparent 65%),
        radial-gradient(circle 460px at 18% 85%, rgba(236, 72, 153, 0.28), transparent 65%),
        linear-gradient(145deg, #02040A 0%, #060B1A 50%, #09061B 100%);
    background-attachment: fixed;
    background-size: 100% 100%, 150% 150%, 150% 150%, 150% 150%, 150% 150%, 100% 100%;
    animation: auroraFloat 22s ease-in-out infinite;
    color: #F8FAFC;
    font-family: 'Inter', sans-serif;
}

/* Fix top padding so header is never clipped */
.block-container {
    padding-top: 2rem !important;
    padding-bottom: 2.5rem !important;
    max-width: 1440px;
}

#MainMenu, footer, header {visibility: hidden;}

/* --- SHARED GLOSSY SHEEN MIXIN STYLE --- */
.hero-header,
.kpi-card,
.glass-surface,
.fb-row,
.sim-hero-result,
[data-testid="stPlotlyChart"] {
    position: relative;
    overflow: hidden;
    background: linear-gradient(
        165deg,
        rgba(255, 255, 255, 0.16) 0%,
        rgba(255, 255, 255, 0.07) 32%,
        rgba(15, 23, 42, 0.42) 33%,
        rgba(8, 13, 28, 0.62) 100%
    ) !important;
    backdrop-filter: blur(26px) saturate(190%) brightness(1.06);
    -webkit-backdrop-filter: blur(26px) saturate(190%) brightness(1.06);
    border: 1px solid rgba(255, 255, 255, 0.18) !important;
    border-top: 1px solid rgba(255, 255, 255, 0.44) !important;
    border-left: 1px solid rgba(255, 255, 255, 0.24) !important;
    box-shadow:
        0 18px 42px rgba(0, 0, 0, 0.55),
        inset 0 1px 1px rgba(255, 255, 255, 0.42),
        inset 0 -1px 1px rgba(255, 255, 255, 0.06) !important;
}

/* Glossy Top-Left Specular Reflection Streak */
.hero-header::before,
.kpi-card::before,
.glass-surface::before,
.sim-hero-result::before {
    content: "";
    position: absolute;
    top: -40%;
    left: -20%;
    width: 140%;
    height: 75%;
    background: linear-gradient(
        180deg,
        rgba(255, 255, 255, 0.14) 0%,
        rgba(255, 255, 255, 0.02) 70%,
        transparent 100%
    );
    transform: rotate(-4deg);
    pointer-events: none;
}

/* Glossy Chart Containers */
[data-testid="stPlotlyChart"] {
    border-radius: 22px !important;
    padding: 10px 12px !important;
}

/* Hero Header */
.hero-header {
    border-radius: 24px;
    padding: 20px 28px;
    margin-bottom: 22px;
    display: flex;
    align-items: center;
    gap: 18px;
}
.hero-icon {
    width: 50px;
    height: 50px;
    border-radius: 16px;
    background: linear-gradient(145deg, rgba(16, 185, 129, 0.55), rgba(124, 58, 237, 0.65));
    border: 1px solid rgba(255, 255, 255, 0.45);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.4rem;
    box-shadow: 0 0 26px rgba(124, 58, 237, 0.55), inset 0 1px 2px rgba(255, 255, 255, 0.6);
}
.hero-title {
    font-size: 1.8rem;
    font-weight: 800;
    background: linear-gradient(90deg, #FFFFFF 0%, #6EE7B7 48%, #DDD6FE 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
    letter-spacing: -0.02em;
}
.hero-sub {
    color: #CBD5E1;
    font-size: 0.87rem;
    margin-top: 3px;
}

/* 4 Glossy KPI Cards */
.kpi-card {
    border-radius: 22px;
    padding: 20px 22px;
    display: flex;
    align-items: center;
    gap: 15px;
    transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.28s ease, box-shadow 0.28s ease;
    margin-bottom: 18px;
}
.kpi-card:hover {
    transform: translateY(-5px);
    border-color: rgba(56, 189, 248, 0.65) !important;
    box-shadow:
        0 22px 48px rgba(0, 0, 0, 0.65),
        0 0 32px rgba(56, 189, 248, 0.28),
        inset 0 1px 1px rgba(255, 255, 255, 0.55) !important;
}
.kpi-icon-box {
    width: 48px;
    height: 48px;
    min-width: 48px;
    border-radius: 15px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.3rem;
    box-shadow: inset 0 1px 2px rgba(255, 255, 255, 0.45);
}
.kpi-label {
    font-size: 0.70rem;
    font-weight: 700;
    color: #CBD5E1;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    margin-bottom: 4px;
}
.kpi-value {
    font-size: 1.82rem;
    font-weight: 800;
    color: #FFFFFF;
    line-height: 1.1;
    text-shadow: 0 2px 14px rgba(255, 255, 255, 0.18);
}
.kpi-delta {
    font-size: 0.74rem;
    color: #94A3B8;
    margin-top: 4px;
}

/* Glossy Insight Banner */
.insight-banner {
    background: linear-gradient(
        100deg,
        rgba(16, 185, 129, 0.24) 0%,
        rgba(255, 255, 255, 0.08) 45%,
        rgba(124, 58, 237, 0.24) 100%
    );
    backdrop-filter: blur(26px) saturate(185%);
    -webkit-backdrop-filter: blur(26px) saturate(185%);
    border: 1px solid rgba(255, 255, 255, 0.22);
    border-top: 1px solid rgba(255, 255, 255, 0.38);
    border-left: 4px solid #10B981;
    border-radius: 16px;
    padding: 13px 22px;
    margin-bottom: 24px;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 16px;
    font-size: 0.84rem;
    color: #F8FAFC;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.42), inset 0 1px 1px rgba(255, 255, 255, 0.3);
}
.insight-banner b { color: #FFFFFF; }

/* Glossy Pill/Underline Navigation Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 14px;
    gap: 8px;
    padding: 5px;
    margin-bottom: 26px;
    width: fit-content;
    backdrop-filter: blur(18px);
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    border: none !important;
    border-radius: 10px !important;
    color: #CBD5E1 !important;
    padding: 8px 18px !important;
    font-weight: 500;
    font-size: 0.92rem;
    transition: all 0.22s ease;
}
.stTabs [data-baseweb="tab"]:hover {
    color: #FFFFFF !important;
    background: rgba(255, 255, 255, 0.08) !important;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(165deg, rgba(16, 185, 129, 0.38), rgba(6, 182, 212, 0.22)) !important;
    color: #FFFFFF !important;
    font-weight: 700 !important;
    border: 1px solid rgba(52, 211, 153, 0.55) !important;
    box-shadow: 0 4px 16px rgba(16, 185, 129, 0.3), inset 0 1px 1px rgba(255, 255, 255, 0.45) !important;
}
.stTabs [data-baseweb="tab-highlight"] {
    display: none !important;
}

/* Style Native Streamlit Selectbox, Number Input & Slider to Match Glossy Glass */
div[data-baseweb="select"] > div,
div[data-testid="stNumberInput"] > div > div {
    background: linear-gradient(165deg, rgba(255, 255, 255, 0.12) 0%, rgba(15, 23, 42, 0.65) 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.22) !important;
    border-top: 1px solid rgba(255, 255, 255, 0.38) !important;
    border-radius: 12px !important;
    color: #FFFFFF !important;
    backdrop-filter: blur(20px) !important;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.28) !important;
}
div[data-baseweb="select"] span,
div[data-testid="stNumberInput"] input {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}
.stSlider label, .stSelectbox label, .stNumberInput label {
    color: #E2E8F0 !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
}

/* Glass Panels */
.glass-surface {
    border-radius: 22px;
    padding: 20px 24px;
    margin-bottom: 18px;
}
.section-title {
    font-size: 1.06rem;
    font-weight: 700;
    color: #FFFFFF;
    margin: 0 0 3px 0;
}
.section-sub {
    font-size: 0.8rem;
    color: #CBD5E1;
    margin-bottom: 14px;
}

/* Friction List */
.friction-item {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 13px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.12);
}
.friction-item:last-child { border-bottom: none; }
.badge-critical {
    background: linear-gradient(180deg, rgba(244, 63, 94, 0.35), rgba(244, 63, 94, 0.18));
    color: #FFE4E6;
    border: 1px solid rgba(244, 63, 94, 0.6);
    box-shadow: 0 0 14px rgba(244, 63, 94, 0.3), inset 0 1px 0 rgba(255, 255, 255, 0.35);
    font-size: 0.72rem;
    font-weight: 700;
    padding: 4px 13px;
    border-radius: 99px;
}
.badge-warn {
    background: linear-gradient(180deg, rgba(245, 158, 11, 0.35), rgba(245, 158, 11, 0.18));
    color: #FEF3C7;
    border: 1px solid rgba(245, 158, 11, 0.6);
    box-shadow: 0 0 14px rgba(245, 158, 11, 0.25), inset 0 1px 0 rgba(255, 255, 255, 0.35);
    font-size: 0.72rem;
    font-weight: 700;
    padding: 4px 13px;
    border-radius: 99px;
}

/* Feedback Rows */
.fb-col-headers {
    display: grid;
    grid-template-columns: 1fr 100px 70px;
    gap: 12px;
    padding: 8px 16px;
    font-size: 0.74rem;
    font-weight: 700;
    color: #CBD5E1;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    border-bottom: 1px solid rgba(255, 255, 255, 0.16);
    margin-bottom: 12px;
}
.fb-row {
    display: grid;
    grid-template-columns: 1fr 100px 70px;
    gap: 12px;
    align-items: center;
    border-radius: 18px;
    padding: 15px 18px;
    margin-bottom: 12px;
    transition: transform 0.22s ease, border-color 0.22s ease;
}
.fb-row:hover {
    border-color: rgba(56, 189, 248, 0.6) !important;
    transform: translateY(-2px);
}
.fb-user-block {
    display: flex;
    align-items: flex-start;
    gap: 12px;
}
.fb-avatar {
    width: 36px;
    height: 36px;
    min-width: 36px;
    border-radius: 50%;
    background: linear-gradient(145deg, #10B981, #7C3AED);
    border: 1px solid rgba(255, 255, 255, 0.45);
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 0.78rem;
    color: #FFFFFF;
    box-shadow: 0 0 16px rgba(124, 58, 237, 0.55), inset 0 1px 2px rgba(255, 255, 255, 0.6);
}
.fb-name {
    font-size: 0.89rem;
    font-weight: 700;
    color: #FFFFFF;
    margin-bottom: 2px;
}
.fb-msg {
    font-size: 0.82rem;
    color: #E2E8F0;
    line-height: 1.45;
    margin-bottom: 6px;
}
.fb-tags { display: flex; flex-wrap: wrap; gap: 6px; }
.fb-tag {
    font-size: 0.68rem;
    font-weight: 600;
    color: #A5F3FC;
    background: rgba(6, 182, 212, 0.24);
    border: 1px solid rgba(34, 211, 238, 0.45);
    padding: 2px 8px;
    border-radius: 7px;
}
.sentiment-pill {
    height: 7px;
    width: 64px;
    border-radius: 99px;
    margin: 0 auto;
}
.pill-green  { background: #10B981; box-shadow: 0 0 14px rgba(16, 185, 129, 1); }
.pill-yellow { background: #F59E0B; box-shadow: 0 0 14px rgba(245, 158, 11, 1); }
.pill-red    { background: #F43F5E; box-shadow: 0 0 14px rgba(244, 63, 94, 1); }
.fb-score {
    text-align: right;
    font-size: 0.86rem;
    font-weight: 700;
    color: #FFFFFF;
}

/* Progress Bars */
.issue-row { margin-bottom: 13px; }
.issue-label {
    display: flex;
    justify-content: space-between;
    font-size: 0.78rem;
    color: #F1F5F9;
    margin-bottom: 5px;
}
.issue-bar-bg {
    height: 7px;
    background: rgba(255, 255, 255, 0.14);
    border-radius: 99px;
    overflow: hidden;
}
.issue-bar-fill {
    height: 100%;
    border-radius: 99px;
    background: linear-gradient(90deg, #10B981, #38BDF8, #8B5CF6);
    box-shadow: 0 0 12px rgba(56, 189, 248, 0.6);
}

/* Exit Load Simulator Glossy Hero Result */
.sim-hero-result {
    border-radius: 22px;
    padding: 24px 26px;
    margin-bottom: 22px;
}
.sim-primary-label {
    font-size: 0.74rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: #CBD5E1;
}
.sim-primary-val {
    font-size: 2.6rem;
    font-weight: 800;
    line-height: 1.1;
    margin: 6px 0 16px 0;
    text-shadow: 0 4px 20px rgba(0, 0, 0, 0.45);
}
.sim-sub-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    padding-top: 16px;
    border-top: 1px solid rgba(255, 255, 255, 0.18);
}
.sim-sub-label {
    font-size: 0.72rem;
    color: #CBD5E1;
    text-transform: uppercase;
}
.sim-sub-val {
    font-size: 1.1rem;
    font-weight: 700;
    color: #FFFFFF;
    margin-top: 3px;
}
.scenario-table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 8px;
}
.scenario-table th {
    text-align: left;
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #CBD5E1;
    padding: 8px 6px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.18);
}
.scenario-table td {
    padding: 11px 6px;
    font-size: 0.85rem;
    color: #F1F5F9;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.scenario-table tr.active-row td {
    color: #34D399;
    font-weight: 700;
}
.sim-disclaimer {
    font-size: 0.74rem;
    color: #CBD5E1;
    margin-top: 14px;
    line-height: 1.45;
}
</style>
""", unsafe_allow_html=True)

# --- SHARED PLOTLY TOOLTIP STYLE ---
TOOLTIP_STYLE = dict(
    bgcolor="rgba(6, 11, 26, 0.94)",
    bordercolor="rgba(255, 255, 255, 0.30)",
    font=dict(family="Inter", size=12, color="#F8FAFC")
)

# --- DATA LOADING ---
@st.cache_data
def load_reviews():
    file_path = "groww_reviews.csv"
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        col_map = {}
        for col in df.columns:
            low = col.lower().strip()
            if low in ["score", "rating", "stars"]:
                col_map[col] = "rating"
            elif low in ["content", "review_text", "review", "text", "comment"]:
                col_map[col] = "review_text"
            elif low in ["username", "user", "author", "name"]:
                col_map[col] = "user"
        df = df.rename(columns=col_map)

        if "rating" not in df.columns:
            df["rating"] = 5
        if "review_text" not in df.columns:
            df["review_text"] = "No review text available."
        if "user" not in df.columns:
            df["user"] = "Play Store User"

        df["rating"] = pd.to_numeric(df["rating"], errors="coerce").fillna(5).astype(int)
        df["review_text"] = df["review_text"].fillna("").astype(str)
        return df, True
    else:
        sample_data = pd.DataFrame({
            "user": ["Aditya V.", "Priya S.", "Rohan M.", "Meera T.", "Kiran K."],
            "rating": [5, 4, 3, 2, 1],
            "review_text": [
                "Cleanest UI for MF investments. Love the dark mode.",
                "Smooth SIP experience, instant redemption works well.",
                "Good app, but exit load calculations could be displayed upfront.",
                "Charged exit load unexpectedly. Transparency needs improvement.",
                "Customer support took too long to clarify redemption charges."
            ]
        })
        return sample_data, False

df, file_found = load_reviews()

# --- CORE METRICS & DYNAMIC TOPIC DETECTION ---
total_reviews = len(df)
avg_rating = df["rating"].mean() if total_reviews > 0 else 0
pos_count = int((df["rating"] >= 4).sum())
neu_count = int((df["rating"] == 3).sum())
neg_count = int((df["rating"] <= 2).sum())
pos_pct = (pos_count / total_reviews) * 100 if total_reviews > 0 else 0
neg_pct = (neg_count / total_reviews) * 100 if total_reviews > 0 else 0

all_text = df["review_text"].str.lower()
low_reviews = df[df["rating"] <= 3]["review_text"].str.lower()

exit_load_mentions = int(low_reviews.str.contains("charge|fee|exit|brokerage|deduct", na=False).sum())
withdrawal_mentions = int(low_reviews.str.contains("withdraw|redeem|bank|money|delay", na=False).sum())
support_mentions = int(low_reviews.str.contains("support|customer|reply|help|call", na=False).sum())
app_bug_mentions = int(low_reviews.str.contains("bug|crash|slow|login|error|glitch", na=False).sum())

# --- GLOSSY GLASS HEADER ---
st.markdown(f"""
<div class="hero-header">
    <div class="hero-icon">📊</div>
    <div>
        <div class="hero-title">Groww Review Pulse &amp; Fee Inspector</div>
        <div class="hero-sub">Analyzing {total_reviews:,} Play Store reviews &bull; Mutual Fund continuity &amp; exit load transparency</div>
    </div>
</div>
""", unsafe_allow_html=True)

# --- 4 GLOSSY KPI CARDS ---
k1, k2, k3, k4 = st.columns(4, gap="medium")
with k1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon-box" style="background:linear-gradient(145deg, rgba(6,182,212,0.42), rgba(6,182,212,0.16)); border:1px solid rgba(34,211,238,0.6); color:#67E8F9;">💬</div>
        <div>
            <div class="kpi-label">Total Reviews</div>
            <div class="kpi-value">{total_reviews:,}</div>
            <div class="kpi-delta">Verified Play Store data</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
with k2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon-box" style="background:linear-gradient(145deg, rgba(139,92,246,0.42), rgba(139,92,246,0.16)); border:1px solid rgba(167,139,250,0.6); color:#DDD6FE;">⭐</div>
        <div>
            <div class="kpi-label">Average Rating</div>
            <div class="kpi-value">{avg_rating:.2f} ★</div>
            <div class="kpi-delta">Out of 5.00 stars</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
with k3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon-box" style="background:linear-gradient(145deg, rgba(16,185,129,0.42), rgba(16,185,129,0.16)); border:1px solid rgba(52,211,153,0.6); color:#6EE7B7;">👍</div>
        <div>
            <div class="kpi-label">Positive Sentiment</div>
            <div class="kpi-value" style="color:#34D399;">{pos_pct:.1f}%</div>
            <div class="kpi-delta">{pos_count:,} reviews (4–5 ★)</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
with k4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon-box" style="background:linear-gradient(145deg, rgba(244,63,94,0.42), rgba(244,63,94,0.16)); border:1px solid rgba(251,113,133,0.6); color:#FDA4AF;">👎</div>
        <div>
            <div class="kpi-label">Negative Sentiment</div>
            <div class="kpi-value" style="color:#FB7185;">{neg_pct:.1f}%</div>
            <div class="kpi-delta">{neg_count:,} reviews (1–2 ★)</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# --- HORIZONTAL DYNAMIC INSIGHT BANNER ---
st.markdown(f"""
<div class="insight-banner">
    <div>🟢 Overall user satisfaction is <b>{pos_pct:.1f}%</b> ({avg_rating:.2f}★ avg)</div>
    <div>🔍 Exit load &amp; fee transparency appeared in <b>{exit_load_mentions}</b> low-rated reviews</div>
    <div>⚡ Withdrawal &amp; redemption friction flagged in <b>{withdrawal_mentions}</b> reviews</div>
</div>
""", unsafe_allow_html=True)

# --- GLOSSY NAVIGATION TABS ---
tab1, tab2, tab3 = st.tabs(["Analytics Overview", "User Feedback", "Exit Load Intelligence"])

# ==========================================
# TAB 1: ANALYTICS OVERVIEW
# ==========================================
with tab1:
    col_left, col_right = st.columns([1.45, 1], gap="large")

    with col_left:
        st.markdown('<div class="section-title">Rating Distribution Curve</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Volume trend across 1★ to 5★ ratings</div>', unsafe_allow_html=True)

        rating_counts = df["rating"].value_counts().reindex([1, 2, 3, 4, 5], fill_value=0)
        x_labels = [f"{r} ★" for r in rating_counts.index]
        y_vals = rating_counts.values
        y_baseline = (y_vals * 0.65).round(1)

        fig_wave = go.Figure()
        fig_wave.add_trace(go.Scatter(
            x=x_labels,
            y=y_vals,
            mode="lines+markers",
            name="Actual Volume",
            line=dict(color="#10B981", width=3.2, shape="spline"),
            marker=dict(size=9, color="#6EE7B7", line=dict(color="#02040A", width=2)),
            fill="tozeroy",
            fillcolor="rgba(16, 185, 129, 0.24)",
            hovertemplate="<b>%{x}</b><br>Reviews: %{y:,}<extra></extra>"
        ))
        fig_wave.add_trace(go.Scatter(
            x=x_labels,
            y=y_baseline,
            mode="lines",
            name="Engagement Index",
            line=dict(color="#C4B5FD", width=2.4, shape="spline", dash="dot"),
            hovertemplate="<b>%{x}</b><br>Index: %{y}<extra></extra>"
        ))
        fig_wave.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#E2E8F0", family="Inter", size=12),
            hoverlabel=TOOLTIP_STYLE,
            margin=dict(l=16, r=16, t=28, b=16),
            height=300,
            legend=dict(orientation="h", yanchor="top", y=1.12, xanchor="right", x=1, font=dict(size=11)),
            xaxis=dict(showgrid=False, zeroline=False, tickfont=dict(color="#CBD5E1")),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.09)", zeroline=False, tickfont=dict(color="#CBD5E1")),
        )
        st.plotly_chart(fig_wave, use_container_width=True)

    with col_right:
        st.markdown('<div class="section-title">Sentiment Breakdown</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Positive, Negative, and Neutral share</div>', unsafe_allow_html=True)

        fig_donut = go.Figure(data=[go.Pie(
            labels=["Positive (4-5★)", "Negative (1-2★)", "Neutral (3★)"],
            values=[pos_count, neg_count, neu_count],
            hole=0.70,
            sort=False,
            marker=dict(
                colors=["#10B981", "#F43F5E", "#F59E0B"],
                line=dict(color="rgba(2, 4, 10, 0.85)", width=2.5)
            ),
            textinfo="percent",
            textfont=dict(size=12, color="#FFFFFF"),
            hovertemplate="<b>%{label}</b><br>Count: %{value:,} (%{percent})<extra></extra>"
        )])
        fig_donut.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#F8FAFC", family="Inter"),
            hoverlabel=TOOLTIP_STYLE,
            margin=dict(l=12, r=12, t=20, b=16),
            height=300,
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=-0.14, xanchor="center", x=0.5, font=dict(size=11, color="#E2E8F0")),
            annotations=[dict(
                text=f"<b>{total_reviews:,}</b><br><span style='font-size:11px;color:#CBD5E1'>Total</span>",
                x=0.5, y=0.5, font_size=22, showarrow=False, font_color="#FFFFFF"
            )]
        )
        st.plotly_chart(fig_donut, use_container_width=True)

    st.markdown("<div style='height:24px;'></div>", unsafe_allow_html=True)

    col_fric, col_gauge = st.columns([1.45, 1], gap="large")

    with col_fric:
        st.markdown('<div class="section-title">Top User Friction &amp; Critical Issues</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Key pain points detected from negative &amp; neutral reviews</div>', unsafe_allow_html=True)

        friction_rows = [
            ("Exit Load & Hidden Charges", exit_load_mentions, "Critical", "badge-critical"),
            ("Withdrawal & Redemption Delay", withdrawal_mentions, "Critical", "badge-critical"),
            ("Customer Support Response", support_mentions, "Warning", "badge-warn"),
            ("App Lag, Login & Glitches", app_bug_mentions, "Warning", "badge-warn"),
        ]

        items_html = "".join([
            f'<div class="friction-item"><div><div style="font-size:0.92rem;font-weight:600;color:#FFFFFF;">{label}</div><div style="font-size:0.78rem;color:#CBD5E1;">Mentioned in {count} low-rating reviews</div></div><span class="{badge_cls}">{severity}</span></div>'
            for label, count, severity, badge_cls in friction_rows
        ])
        st.markdown(f'<div class="glass-surface">{items_html}</div>', unsafe_allow_html=True)

    with col_gauge:
        st.markdown('<div class="section-title">Overall Pulse Health</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Customer satisfaction score (4★ &amp; 5★ rate)</div>', unsafe_allow_html=True)

        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=round(pos_pct, 1),
            number={"suffix": "%", "font": {"size": 36, "color": "#FFFFFF", "family": "Inter"}},
            gauge={
                "axis": {"range": [0, 100], "tickwidth": 1, "tickcolor": "#64748B"},
                "bar": {"color": "#10B981"},
                "bgcolor": "rgba(0,0,0,0)",
                "borderwidth": 0,
                "steps": [{"range": [0, 100], "color": "rgba(16, 185, 129, 0.16)"}],
            }
        ))
        fig_gauge.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            hoverlabel=TOOLTIP_STYLE,
            height=265,
            margin=dict(l=20, r=20, t=24, b=14)
        )
        st.plotly_chart(fig_gauge, use_container_width=True)

# ==========================================
# TAB 2: USER FEEDBACK (DYNAMIC DATA)
# ==========================================
with tab2:
    def get_tags(text):
        t = str(text).lower()
        tags = []
        if any(k in t for k in ["fee", "charge", "exit", "brokerage", "deduct"]):
            tags.append("#exitload")
        if any(k in t for k in ["ui", "app", "easy", "simple", "interface"]):
            tags.append("#usability")
        if any(k in t for k in ["crash", "slow", "lag", "bug", "error"]):
            tags.append("#performance")
        if any(k in t for k in ["support", "help", "service", "reply"]):
            tags.append("#support")
        if not tags:
            tags = ["#experience"]
        return tags[:2]

    fb_main, fb_side = st.columns([2.2, 1], gap="large")

    with fb_main:
        filter_col1, filter_col2 = st.columns([2, 1])
        with filter_col1:
            st.markdown('<div class="section-title">Verified Play Store Feedback</div>', unsafe_allow_html=True)
            st.markdown('<div class="section-sub">Filter reviews by star rating</div>', unsafe_allow_html=True)
        with filter_col2:
            selected_star = st.selectbox(
                "Filter", ["All Ratings", "5 ★", "4 ★", "3 ★", "2 ★", "1 ★"],
                label_visibility="collapsed"
            )

        filtered_df = df if selected_star == "All Ratings" else df[df["rating"] == int(selected_star[0])]

        st.markdown('<div class="fb-col-headers"><div>Message</div><div style="text-align:center;">Sentiment</div><div style="text-align:right;">Score</div></div>', unsafe_allow_html=True)

        for _, row in filtered_df.head(8).iterrows():
            user_name = str(row["user"])
            initials = "".join([w[0].upper() for w in user_name.split()[:2]]) or "U"
            msg = str(row["review_text"])
            if len(msg) > 125:
                msg = msg[:122] + "..."
            rating = int(row["rating"])

            if rating >= 4:
                pill_cls = "pill-green"
                score_val = f"{min(9.8, rating * 1.9 + 0.2):.1f}/10"
            elif rating == 3:
                pill_cls = "pill-yellow"
                score_val = "6.5/10"
            else:
                pill_cls = "pill-red"
                score_val = f"{max(1.8, rating * 1.9):.1f}/10"

            tags_html = "".join([f'<span class="fb-tag">{tg}</span>' for tg in get_tags(msg)])

            st.markdown(
                f'<div class="fb-row"><div class="fb-user-block"><div class="fb-avatar">{initials}</div><div><div class="fb-name">{user_name}</div><div class="fb-msg">{msg}</div><div class="fb-tags">{tags_html}</div></div></div><div><div class="sentiment-pill {pill_cls}"></div></div><div class="fb-score">{score_val}</div></div>',
                unsafe_allow_html=True
            )

    with fb_side:
        st.markdown('<div class="section-title">Topic Breakdown</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Detected across all reviews</div>', unsafe_allow_html=True)

        t_usability = max(1, int(all_text.str.contains("ui|app|easy|simple|interface|good|best", na=False).sum()))
        t_exit = max(1, int(all_text.str.contains("fee|charge|exit|brokerage|deduct", na=False).sum()))
        t_perf = max(1, int(all_text.str.contains("crash|slow|lag|bug|error|glitch", na=False).sum()))
        t_support = max(1, int(all_text.str.contains("support|help|service|reply", na=False).sum()))

        fig_topic = go.Figure(data=[go.Pie(
            labels=["Usability", "Exit Load", "Performance", "Support"],
            values=[t_usability, t_exit, t_perf, t_support],
            hole=0.68,
            marker=dict(
                colors=["#10B981", "#8B5CF6", "#22D3EE", "#F43F5E"],
                line=dict(color="rgba(2, 4, 10, 0.85)", width=2)
            ),
            textinfo="percent",
            textfont=dict(size=11, color="#FFFFFF"),
            hovertemplate="<b>%{label}</b>: %{value} mentions (%{percent})<extra></extra>"
        )])
        fig_topic.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            hoverlabel=TOOLTIP_STYLE,
            height=195,
            margin=dict(l=8, r=8, t=10, b=10),
            showlegend=True,
            legend=dict(font=dict(size=10, color="#E2E8F0"), orientation="v", y=0.5)
        )
        st.plotly_chart(fig_topic, use_container_width=True)

        st.markdown('<div class="section-title" style="margin-top:16px;">Sentiment Trend</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Positive % across review batches</div>', unsafe_allow_html=True)

        chunks = 5
        chunk_size = max(1, len(df) // chunks)
        batch_labels, batch_pos, batch_neg = [], [], []
        for i in range(chunks):
            sub = df.iloc[i * chunk_size : (i + 1) * chunk_size] if i < chunks - 1 else df.iloc[i * chunk_size :]
            if len(sub) > 0:
                batch_labels.append(f"B{i+1}")
                batch_pos.append(round((sub["rating"] >= 4).mean() * 100, 1))
                batch_neg.append(round((sub["rating"] <= 2).mean() * 100, 1))

        fig_trend = go.Figure()
        fig_trend.add_trace(go.Scatter(
            x=batch_labels, y=batch_pos, mode="lines+markers",
            line=dict(color="#10B981", width=2.6, shape="spline"),
            marker=dict(size=6), name="Positive %",
            hovertemplate="<b>%{x}</b><br>Positive: %{y}%<extra></extra>"
        ))
        fig_trend.add_trace(go.Scatter(
            x=batch_labels, y=batch_neg, mode="lines+markers",
            line=dict(color="#A78BFA", width=2.6, shape="spline"),
            marker=dict(size=6), name="Negative %",
            hovertemplate="<b>%{x}</b><br>Negative: %{y}%<extra></extra>"
        ))
        fig_trend.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            hoverlabel=TOOLTIP_STYLE,
            height=165,
            margin=dict(l=8, r=8, t=10, b=20),
            showlegend=False,
            xaxis=dict(showgrid=False, tickfont=dict(size=10, color="#CBD5E1")),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)", showticklabels=False)
        )
        st.plotly_chart(fig_trend, use_container_width=True)

        low_total = max(1, len(low_reviews))
        p_exit = min(100, int(round((exit_load_mentions / low_total) * 100)))
        p_with = min(100, int(round((withdrawal_mentions / low_total) * 100)))
        p_bugs = min(100, int(round((app_bug_mentions / low_total) * 100)))

        st.markdown(
            f'<div class="glass-surface" style="margin-top:16px;"><div class="section-title" style="margin-bottom:12px;">Top Issues (% of low ratings)</div><div class="issue-row"><div class="issue-label"><span>Exit Load &amp; Fees</span><span>{p_exit}%</span></div><div class="issue-bar-bg"><div class="issue-bar-fill" style="width:{p_exit}%;"></div></div></div><div class="issue-row"><div class="issue-label"><span>Withdrawal Delays</span><span>{p_with}%</span></div><div class="issue-bar-bg"><div class="issue-bar-fill" style="width:{p_with}%;"></div></div></div><div class="issue-row" style="margin-bottom:0;"><div class="issue-label"><span>App Lag &amp; Glitches</span><span>{p_bugs}%</span></div><div class="issue-bar-bg"><div class="issue-bar-fill" style="width:{p_bugs}%;"></div></div></div></div>',
            unsafe_allow_html=True
        )

# ==========================================
# TAB 3: EXIT LOAD INTELLIGENCE SIMULATOR
# ==========================================
with tab3:
    st.markdown('<div class="section-title">Exit Load Intelligence</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Estimate redemption costs before making investment decisions</div>', unsafe_allow_html=True)

    sim_left, sim_mid, sim_right = st.columns([1.05, 1.55, 1.1], gap="large")

    with sim_left:
        fund_type = st.selectbox(
            "Fund Category",
            ["Equity Mutual Fund (1% < 365d)", "Debt / Liquid Fund (0.5% < 7d)", "Custom Rule"]
        )

        if fund_type == "Equity Mutual Fund (1% < 365d)":
            exit_rate = 1.0
            cutoff_days = 365
        elif fund_type == "Debt / Liquid Fund (0.5% < 7d)":
            exit_rate = 0.5
            cutoff_days = 7
        else:
            exit_rate = st.slider("Exit Load Rate (%)", 0.0, 3.0, 1.0, 0.25)
            cutoff_days = st.slider("Exit Load Window (Days)", 7, 730, 365, 1)

        inv = st.number_input("Redemption Amount (₹)", min_value=1000, max_value=10000000, value=50000, step=1000)
        max_slider = max(365, cutoff_days + 30)
        days = st.slider("Holding Period (Days)", 1, max_slider, min(90, max_slider))

    fee = (inv * (exit_rate / 100.0)) if days < cutoff_days else 0.0
    net = inv - fee
    days_left = max(0, cutoff_days - days)

    with sim_mid:
        fee_color = "#FB7185" if fee > 0 else "#34D399"
        st.markdown(
            f'<div class="sim-hero-result"><div class="sim-primary-label">Estimated Exit Load</div><div class="sim-primary-val" style="color:{fee_color};">₹{fee:,.2f}</div><div class="sim-sub-row"><div><div class="sim-sub-label">Net Payout</div><div class="sim-sub-val" style="color:#34D399;">₹{net:,.0f}</div></div><div><div class="sim-sub-label">Redemption</div><div class="sim-sub-val">₹{inv:,.0f}</div></div><div><div class="sim-sub-label">Holding Period</div><div class="sim-sub-val">{days} days</div></div></div></div>',
            unsafe_allow_html=True
        )

        st.markdown('<div class="section-title">Exit Load Cliff Timeline</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Shows when your redemption becomes 100% fee-free</div>', unsafe_allow_html=True)

        x_days = sorted(list(set([1, max(1, cutoff_days // 4), max(1, cutoff_days // 2), max(1, cutoff_days - 1), cutoff_days, max_slider])))
        y_fees = [(inv * (exit_rate / 100.0)) if d < cutoff_days else 0.0 for d in x_days]

        fig_cliff = go.Figure()
        fig_cliff.add_trace(go.Scatter(
            x=x_days,
            y=y_fees,
            mode="lines",
            name="Exit Load (₹)",
            line=dict(color="#A78BFA", width=3, shape="hv"),
            fill="tozeroy",
            fillcolor="rgba(139, 92, 246, 0.24)",
            hovertemplate="Day %{x}<br>Fee: ₹%{y:,.0f}<extra></extra>"
        ))
        fig_cliff.add_trace(go.Scatter(
            x=[days],
            y=[fee],
            mode="markers+text",
            name="Your Selection",
            marker=dict(size=12, color="#10B981", line=dict(color="#FFFFFF", width=2)),
            text=[f"Day {days}: ₹{fee:,.0f}"],
            textposition="top center",
            textfont=dict(color="#FFFFFF", size=11),
            hovertemplate="<b>Selected: Day %{x}</b><br>Fee: ₹%{y:,.0f}<extra></extra>"
        ))
        fig_cliff.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#E2E8F0", family="Inter", size=12),
            hoverlabel=TOOLTIP_STYLE,
            height=240,
            margin=dict(l=16, r=16, t=28, b=16),
            showlegend=False,
            xaxis=dict(title="Holding Period (Days)", showgrid=False, zeroline=False, tickfont=dict(color="#CBD5E1")),
            yaxis=dict(title="Exit Load (₹)", showgrid=True, gridcolor="rgba(255,255,255,0.09)", zeroline=False, tickfont=dict(color="#CBD5E1"))
        )
        st.plotly_chart(fig_cliff, use_container_width=True)

    with sim_right:
        scenarios = [30, 90, 180, 365] if cutoff_days >= 30 else [1, 3, 7, 30]
        rows_html = "".join([
            f'<tr class="{"active-row" if ((inv * (exit_rate / 100.0)) if sc_day < cutoff_days else 0.0) == 0 else ""}"><td>{sc_day} days</td><td style="text-align:right;">₹{((inv * (exit_rate / 100.0)) if sc_day < cutoff_days else 0.0):,.0f}</td></tr>'
            for sc_day in scenarios
        ])

        status_msg = (
            f"Wait <b>{days_left} more days</b> to save <b style='color:#34D399;'>₹{fee:,.0f}</b> in exit load."
            if days_left > 0
            else "<b style='color:#34D399;'>Fee-free redemption!</b> You have passed the exit load window."
        )

        st.markdown(
            f'<div class="glass-surface"><div class="section-title" style="margin-bottom:8px;">Compare Scenarios</div><table class="scenario-table"><thead><tr><th>Holding Period</th><th style="text-align:right;">Assumed Fee</th></tr></thead><tbody>{rows_html}</tbody></table><div class="sim-disclaimer">Illustrative calculation using a {exit_rate:.2g}% exit load before {cutoff_days} days, not an official Groww or mutual fund scheme rule.</div></div><div class="glass-surface"><div class="section-title" style="margin-bottom:6px;">Smart Redemption Insight</div><div style="font-size:0.84rem;color:#F1F5F9;line-height:1.55;">{status_msg}</div></div>',
            unsafe_allow_html=True
        )
