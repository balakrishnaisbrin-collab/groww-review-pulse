import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import os
import math

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Groww Review Pulse & Fee Inspector",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- MINIMALIST SVG ICONS ---
ICON_PULSE = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#00D09C" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>'
ICON_MSG = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#94A3B8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path></svg>'
ICON_STAR = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#94A3B8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>'
ICON_UP = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#00D09C" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"></polyline><polyline points="17 6 23 6 23 12"></polyline></svg>'
ICON_DOWN = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#F43F5E" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 18 13.5 8.5 8.5 13.5 1 6"></polyline><polyline points="17 18 23 18 23 12"></polyline></svg>'

PLOTLY_CONFIG = {"displayModeBar": False}

# --- PREMIUM DUAL-TONE AMBIENT LIGHTING & FROSTED GLASS CSS ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* Rich Obsidian Base + Smooth Dual-Tone Ambient Lighting (Emerald + Sapphire/Indigo) */
.stApp {
    background-color: #050812;
    background-image:
        radial-gradient(ellipse 60% 50% at 15% 10%, rgba(0, 208, 156, 0.34), transparent 65%),
        radial-gradient(ellipse 55% 50% at 85% 15%, rgba(59, 130, 246, 0.30), transparent 65%),
        radial-gradient(ellipse 50% 45% at 75% 88%, rgba(99, 102, 241, 0.24), transparent 65%),
        radial-gradient(ellipse 45% 40% at 18% 85%, rgba(16, 185, 129, 0.18), transparent 65%),
        linear-gradient(160deg, #050812 0%, #091022 50%, #070B18 100%);
    background-attachment: fixed;
    color: #F8FAFC;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    -webkit-font-smoothing: antialiased;
}

.block-container {
    padding-top: 2rem !important;
    padding-bottom: 3rem !important;
    max-width: 1380px;
}

#MainMenu, footer, header {visibility: hidden;}

/* Frosted Translucent Glass Cards */
.hero-header,
.kpi-card,
.glass-surface,
.fb-row,
.sim-hero-result,
[data-testid="stPlotlyChart"] {
    background: linear-gradient(
        145deg,
        rgba(255, 255, 255, 0.085) 0%,
        rgba(255, 255, 255, 0.03) 45%,
        rgba(15, 23, 42, 0.36) 100%
    ) !important;
    backdrop-filter: blur(28px) saturate(180%) !important;
    -webkit-backdrop-filter: blur(28px) saturate(180%) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-top: 1px solid rgba(255, 255, 255, 0.24) !important;
    border-left: 1px solid rgba(255, 255, 255, 0.16) !important;
    box-shadow:
        0 16px 38px rgba(0, 0, 0, 0.42),
        inset 0 1px 0 rgba(255, 255, 255, 0.16) !important;
}

[data-testid="stPlotlyChart"] {
    border-radius: 18px !important;
    padding: 10px 12px !important;
}

/* Header */
.hero-header {
    border-radius: 18px;
    padding: 18px 24px;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.hero-left { display: flex; align-items: center; gap: 14px; }
.hero-icon {
    width: 42px;
    height: 42px;
    border-radius: 12px;
    background: rgba(0, 208, 156, 0.14);
    border: 1px solid rgba(0, 208, 156, 0.34);
    display: flex;
    align-items: center;
    justify-content: center;
}
.hero-title {
    font-size: 1.38rem;
    font-weight: 700;
    color: #FFFFFF;
    letter-spacing: -0.025em;
    margin: 0;
}
.hero-sub { color: #CBD5E1; font-size: 0.82rem; margin-top: 2px; }
.hero-badge {
    font-size: 0.72rem;
    font-weight: 600;
    color: #6EE7B7;
    background: rgba(0, 208, 156, 0.12);
    border: 1px solid rgba(0, 208, 156, 0.30);
    backdrop-filter: blur(12px);
    padding: 5px 13px;
    border-radius: 99px;
    letter-spacing: 0.02em;
}

/* KPI Cards */
.kpi-card {
    border-radius: 18px;
    padding: 18px 20px;
    margin-bottom: 16px;
    transition: border-color 0.22s ease, transform 0.22s ease, box-shadow 0.22s ease;
}
.kpi-card:hover {
    border-color: rgba(255, 255, 255, 0.26) !important;
    transform: translateY(-3px);
    box-shadow:
        0 22px 46px rgba(0, 0, 0, 0.52),
        0 0 24px rgba(0, 208, 156, 0.14),
        inset 0 1px 0 rgba(255, 255, 255, 0.28) !important;
}
.kpi-top { display: flex; align-items: center; justify-content: space-between; margin-bottom: 10px; }
.kpi-label { font-size: 0.72rem; font-weight: 600; color: #CBD5E1; text-transform: uppercase; letter-spacing: 0.06em; }
.kpi-value { font-size: 1.85rem; font-weight: 700; color: #FFFFFF; letter-spacing: -0.03em; line-height: 1.1; }
.kpi-delta { font-size: 0.75rem; color: #94A3B8; margin-top: 6px; }

/* Frosted Insight Strip */
.insight-banner {
    background: linear-gradient(90deg, rgba(0, 208, 156, 0.14) 0%, rgba(255, 255, 255, 0.05) 50%, rgba(59, 130, 246, 0.14) 100%);
    backdrop-filter: blur(24px) saturate(175%);
    -webkit-backdrop-filter: blur(24px) saturate(175%);
    border: 1px solid rgba(255, 255, 255, 0.13);
    border-top: 1px solid rgba(255, 255, 255, 0.22);
    border-left: 3px solid #00D09C;
    border-radius: 14px;
    padding: 12px 18px;
    margin-bottom: 24px;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 16px;
    font-size: 0.82rem;
    color: #CBD5E1;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.14);
}
.insight-banner b { color: #FFFFFF; font-weight: 600; }
.dot-green { display:inline-block; width:7px; height:7px; border-radius:50%; background:#00D09C; box-shadow:0 0 8px #00D09C; margin-right:8px; }
.dot-amber { display:inline-block; width:7px; height:7px; border-radius:50%; background:#F59E0B; box-shadow:0 0 8px #F59E0B; margin-right:8px; }
.dot-rose  { display:inline-block; width:7px; height:7px; border-radius:50%; background:#F43F5E; box-shadow:0 0 8px #F43F5E; margin-right:8px; }

/* Clean Underline Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: transparent;
    border-bottom: 1px solid rgba(255, 255, 255, 0.12);
    gap: 28px;
    padding: 0;
    margin-bottom: 24px;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    border: none !important;
    border-bottom: 2px solid transparent !important;
    border-radius: 0 !important;
    color: #94A3B8 !important;
    padding: 8px 2px 12px 2px !important;
    font-weight: 500;
    font-size: 0.9rem;
    transition: color 0.18s ease;
}
.stTabs [data-baseweb="tab"]:hover { color: #FFFFFF !important; }
.stTabs [aria-selected="true"] {
    background: transparent !important;
    color: #FFFFFF !important;
    font-weight: 600 !important;
    border-bottom: 2px solid #00D09C !important;
}
.stTabs [data-baseweb="tab-highlight"] { display: none !important; }

/* Frosted Glass Native Inputs */
div[data-baseweb="select"] > div,
div[data-testid="stNumberInput"] > div > div {
    background: rgba(255, 255, 255, 0.06) !important;
    backdrop-filter: blur(20px) !important;
    border: 1px solid rgba(255, 255, 255, 0.16) !important;
    border-top: 1px solid rgba(255, 255, 255, 0.25) !important;
    border-radius: 10px !important;
    color: #FFFFFF !important;
}
div[data-baseweb="select"] span,
div[data-testid="stNumberInput"] input {
    color: #F8FAFC !important;
    font-weight: 500 !important;
}
.stSlider label, .stSelectbox label, .stNumberInput label {
    color: #CBD5E1 !important;
    font-weight: 500 !important;
    font-size: 0.82rem !important;
}

/* Panels & Section Titles */
.glass-surface { border-radius: 18px; padding: 20px 22px; margin-bottom: 16px; }
.section-title { font-size: 0.98rem; font-weight: 600; color: #FFFFFF; letter-spacing: -0.01em; margin: 0 0 2px 0; }
.section-sub { font-size: 0.78rem; color: #94A3B8; margin-bottom: 14px; }

/* Friction List */
.friction-item { display: flex; align-items: center; justify-content: space-between; padding: 13px 0; border-bottom: 1px solid rgba(255, 255, 255, 0.09); }
.friction-item:last-child { border-bottom: none; }
.badge-critical {
    background: rgba(244, 63, 94, 0.16);
    color: #FDA4AF;
    border: 1px solid rgba(244, 63, 94, 0.35);
    font-size: 0.70rem;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 6px;
}
.badge-warn {
    background: rgba(245, 158, 11, 0.16);
    color: #FDE68A;
    border: 1px solid rgba(245, 158, 11, 0.35);
    font-size: 0.70rem;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 6px;
}

/* Feedback Rows */
.fb-col-headers {
    display: grid;
    grid-template-columns: 1fr 90px 65px;
    gap: 12px;
    padding: 8px 16px;
    font-size: 0.70rem;
    font-weight: 600;
    color: #94A3B8;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    border-bottom: 1px solid rgba(255, 255, 255, 0.12);
    margin-bottom: 10px;
}
.fb-row {
    display: grid;
    grid-template-columns: 1fr 90px 65px;
    gap: 12px;
    align-items: center;
    border-radius: 16px;
    padding: 14px 16px;
    margin-bottom: 10px;
    transition: border-color 0.18s ease, transform 0.18s ease;
}
.fb-row:hover { border-color: rgba(255, 255, 255, 0.25) !important; transform: translateY(-1px); }
.fb-user-block { display: flex; align-items: flex-start; gap: 12px; }
.fb-avatar {
    width: 32px;
    height: 32px;
    min-width: 32px;
    border-radius: 9px;
    background: rgba(255, 255, 255, 0.09);
    border: 1px solid rgba(255, 255, 255, 0.18);
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 600;
    font-size: 0.74rem;
    color: #FFFFFF;
}
.fb-name { font-size: 0.85rem; font-weight: 600; color: #FFFFFF; margin-bottom: 2px; }
.fb-msg { font-size: 0.80rem; color: #CBD5E1; line-height: 1.45; margin-bottom: 6px; }
.fb-tags { display: flex; flex-wrap: wrap; gap: 6px; }
.fb-tag {
    font-size: 0.67rem;
    font-weight: 500;
    color: #CBD5E1;
    background: rgba(255, 255, 255, 0.07);
    border: 1px solid rgba(255, 255, 255, 0.12);
    padding: 2px 7px;
    border-radius: 5px;
}
.sentiment-pill { height: 5px; width: 48px; border-radius: 99px; margin: 0 auto; }
.pill-green  { background: #00D09C; box-shadow: 0 0 10px rgba(0, 208, 156, 0.7); }
.pill-yellow { background: #F59E0B; box-shadow: 0 0 10px rgba(245, 158, 11, 0.7); }
.pill-red    { background: #F43F5E; box-shadow: 0 0 10px rgba(244, 63, 94, 0.7); }
.fb-score { text-align: right; font-size: 0.82rem; font-weight: 600; color: #FFFFFF; }

/* Progress Bars */
.issue-row { margin-bottom: 12px; }
.issue-label { display: flex; justify-content: space-between; font-size: 0.77rem; color: #E2E8F0; margin-bottom: 5px; }
.issue-bar-bg { height: 5px; background: rgba(255, 255, 255, 0.10); border-radius: 99px; overflow: hidden; }
.issue-bar-fill { height: 100%; border-radius: 99px; background: linear-gradient(90deg, #00D09C, #38BDF8); }

/* Exit Load Simulator */
.sim-hero-result { border-radius: 18px; padding: 22px 24px; margin-bottom: 20px; }
.sim-primary-label { font-size: 0.70rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.06em; color: #94A3B8; }
.sim-primary-val { font-size: 2.4rem; font-weight: 700; letter-spacing: -0.03em; line-height: 1.1; margin: 6px 0 16px 0; }
.sim-sub-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; padding-top: 14px; border-top: 1px solid rgba(255, 255, 255, 0.12); }
.sim-sub-label { font-size: 0.69rem; color: #94A3B8; text-transform: uppercase; letter-spacing: 0.04em; }
.sim-sub-val { font-size: 1.02rem; font-weight: 600; color: #FFFFFF; margin-top: 3px; }
.scenario-table { width: 100%; border-collapse: collapse; margin-top: 6px; }
.scenario-table th { text-align: left; font-size: 0.70rem; text-transform: uppercase; letter-spacing: 0.05em; color: #94A3B8; padding: 8px 4px; border-bottom: 1px solid rgba(255, 255, 255, 0.12); }
.scenario-table td { padding: 10px 4px; font-size: 0.83rem; color: #E2E8F0; border-bottom: 1px solid rgba(255, 255, 255, 0.07); }
.scenario-table tr.active-row td { color: #00D09C; font-weight: 600; }
.sim-disclaimer { font-size: 0.72rem; color: #94A3B8; margin-top: 12px; line-height: 1.45; }
</style>
""", unsafe_allow_html=True)

TOOLTIP_STYLE = dict(
    bgcolor="#0B1120",
    bordercolor="rgba(255, 255, 255, 0.16)",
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
        if "rating" not in df.columns: df["rating"] = 5
        if "review_text" not in df.columns: df["review_text"] = "No review text available."
        if "user" not in df.columns: df["user"] = "Play Store User"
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

# --- CORE METRICS ---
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

# --- HEADER ---
st.markdown(f"""
<div class="hero-header">
    <div class="hero-left">
        <div class="hero-icon">{ICON_PULSE}</div>
        <div>
            <div class="hero-title">Groww Review Pulse &amp; Fee Inspector</div>
            <div class="hero-sub">Play Store sentiment telemetry &bull; Mutual Fund continuity &amp; exit load transparency</div>
        </div>
    </div>
    <div class="hero-badge">{total_reviews:,} Verified Reviews</div>
</div>
""", unsafe_allow_html=True)

# --- 4 KPI CARDS ---
k1, k2, k3, k4 = st.columns(4, gap="medium")
with k1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top"><span class="kpi-label">Total Reviews</span>{ICON_MSG}</div>
        <div class="kpi-value">{total_reviews:,}</div>
        <div class="kpi-delta">Play Store dataset</div>
    </div>
    """, unsafe_allow_html=True)
with k2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top"><span class="kpi-label">Average Rating</span>{ICON_STAR}</div>
        <div class="kpi-value">{avg_rating:.2f} <span style="font-size:1rem;color:#64748B;font-weight:500;">/ 5.0</span></div>
        <div class="kpi-delta">Weighted mean score</div>
    </div>
    """, unsafe_allow_html=True)
with k3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top"><span class="kpi-label">Positive Sentiment</span>{ICON_UP}</div>
        <div class="kpi-value" style="color:#00D09C;">{pos_pct:.1f}%</div>
        <div class="kpi-delta">{pos_count:,} reviews (4–5 stars)</div>
    </div>
    """, unsafe_allow_html=True)
with k4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top"><span class="kpi-label">Negative Sentiment</span>{ICON_DOWN}</div>
        <div class="kpi-value" style="color:#FB7185;">{neg_pct:.1f}%</div>
        <div class="kpi-delta">{neg_count:,} reviews (1–2 stars)</div>
    </div>
    """, unsafe_allow_html=True)

# --- INSIGHT STRIP ---
st.markdown(f"""
<div class="insight-banner">
    <div><span class="dot-green"></span>User satisfaction stands at <b>{pos_pct:.1f}%</b> ({avg_rating:.2f} avg)</div>
    <div><span class="dot-amber"></span>Exit load &amp; fee transparency flagged in <b>{exit_load_mentions}</b> low-rated reviews</div>
    <div><span class="dot-rose"></span>Withdrawal &amp; redemption friction detected in <b>{withdrawal_mentions}</b> reviews</div>
</div>
""", unsafe_allow_html=True)

# --- NAVIGATION TABS ---
tab1, tab2, tab3 = st.tabs(["Analytics Overview", "User Feedback", "Exit Load Intelligence"])

# ==========================================
# TAB 1: ANALYTICS OVERVIEW
# ==========================================
with tab1:
    col_left, col_right = st.columns([1.45, 1], gap="large")

    with col_left:
        st.markdown('<div class="section-title">Rating Distribution Curve</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Volume trend across 1-star to 5-star ratings</div>', unsafe_allow_html=True)

        rating_counts = df["rating"].value_counts().reindex([1, 2, 3, 4, 5], fill_value=0)
        x_labels = [f"{r} Star" for r in rating_counts.index]
        y_vals = rating_counts.values
        y_baseline = (y_vals * 0.65).round(1)

        fig_wave = go.Figure()
        fig_wave.add_trace(go.Scatter(
            x=x_labels, y=y_vals, mode="lines+markers", name="Actual Volume",
            line=dict(color="#00D09C", width=2.5, shape="spline"),
            marker=dict(size=7, color="#00D09C", line=dict(color="#050812", width=2)),
            fill="tozeroy", fillcolor="rgba(0, 208, 156, 0.14)",
            hovertemplate="<b>%{x}</b><br>Reviews: %{y:,}<extra></extra>"
        ))
        fig_wave.add_trace(go.Scatter(
            x=x_labels, y=y_baseline, mode="lines", name="Engagement Index",
            line=dict(color="#94A3B8", width=1.8, shape="spline", dash="dot"),
            hovertemplate="<b>%{x}</b><br>Index: %{y}<extra></extra>"
        ))
        fig_wave.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#94A3B8", family="Inter", size=11),
            hoverlabel=TOOLTIP_STYLE,
            margin=dict(l=12, r=12, t=30, b=12), height=290,
            legend=dict(orientation="h", yanchor="top", y=1.14, xanchor="right", x=1, font=dict(size=11, color="#CBD5E1")),
            xaxis=dict(showgrid=False, zeroline=False, tickfont=dict(color="#CBD5E1")),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.06)", zeroline=False, tickfont=dict(color="#94A3B8")),
        )
        st.plotly_chart(fig_wave, use_container_width=True, config=PLOTLY_CONFIG)

    with col_right:
        st.markdown('<div class="section-title">Sentiment Breakdown</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Distribution of reviews by sentiment</div>', unsafe_allow_html=True)

        neu_pct = (neu_count / total_reviews) * 100 if total_reviews > 0 else 0
        r = 74
        circ = 2 * math.pi * r
        gap = 4

        pos_len = max(0, (pos_pct / 100) * circ - gap)
        neg_len = max(0, (neg_pct / 100) * circ - gap)
        neu_len = max(0, (neu_pct / 100) * circ - gap)

        pos_off = 0
        neg_off = -(pos_len + gap)
        neu_off = -(pos_len + neg_len + 2 * gap)

        st.markdown(f"""
        <div class="glass-surface" style="height:310px; display:flex; align-items:center; justify-content:space-between; gap:18px; padding:18px 22px;">
            <div style="flex:0 0 195px; display:flex; justify-content:center; align-items:center;">
                <svg width="195" height="195" viewBox="0 0 210 210">
                    <defs>
                        <filter id="donutGlow" x="-25%" y="-25%" width="150%" height="150%">
                            <feGaussianBlur stdDeviation="4" result="blur"/>
                            <feMerge>
                                <feMergeNode in="blur"/>
                                <feMergeNode in="SourceGraphic"/>
                            </feMerge>
                        </filter>
                    </defs>
                    <circle cx="105" cy="105" r="{r}" fill="none" stroke="rgba(255,255,255,0.06)" stroke-width="28"/>
                    <circle cx="105" cy="105" r="{r}" fill="none" stroke="#00E599" stroke-width="28"
                        stroke-dasharray="{pos_len:.1f} {circ:.1f}" stroke-dashoffset="{pos_off:.1f}"
                        transform="rotate(-90 105 105)" filter="url(#donutGlow)"/>
                    <circle cx="105" cy="105" r="{r}" fill="none" stroke="#F43F5E" stroke-width="28"
                        stroke-dasharray="{neg_len:.1f} {circ:.1f}" stroke-dashoffset="{neg_off:.1f}"
                        transform="rotate(-90 105 105)" filter="url(#donutGlow)"/>
                    <circle cx="105" cy="105" r="{r}" fill="none" stroke="#F59E0B" stroke-width="28"
                        stroke-dasharray="{neu_len:.1f} {circ:.1f}" stroke-dashoffset="{neu_off:.1f}"
                        transform="rotate(-90 105 105)"/>
                    <circle cx="105" cy="105" r="56" fill="#070B14" stroke="rgba(255,255,255,0.08)" stroke-width="1"/>
                    <text x="105" y="102" text-anchor="middle" fill="#FFFFFF" font-size="24" font-weight="700" font-family="Inter">{total_reviews:,}</text>
                    <text x="105" y="121" text-anchor="middle" fill="#94A3B8" font-size="11" font-weight="500" font-family="Inter">Total</text>
                </svg>
            </div>
            <div style="flex:1; display:flex; flex-direction:column; gap:14px;">
                <div style="display:flex; align-items:center; justify-content:space-between; padding:10px 12px; border-radius:10px; background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.06);">
                    <div style="display:flex; align-items:center; gap:9px;">
                        <span style="width:10px; height:10px; border-radius:3px; background:#00E599; box-shadow:0 0 10px #00E599;"></span>
                        <span style="font-size:0.82rem; color:#E2E8F0; font-weight:500;">Positive (4–5★)</span>
                    </div>
                    <span style="font-size:0.82rem; font-weight:700; color:#00E599;">{pos_count:,} <span style="color:#94A3B8; font-weight:500;">({pos_pct:.1f}%)</span></span>
                </div>
                <div style="display:flex; align-items:center; justify-content:space-between; padding:10px 12px; border-radius:10px; background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.06);">
                    <div style="display:flex; align-items:center; gap:9px;">
                        <span style="width:10px; height:10px; border-radius:3px; background:#F43F5E; box-shadow:0 0 10px #F43F5E;"></span>
                        <span style="font-size:0.82rem; color:#E2E8F0; font-weight:500;">Negative (1–2★)</span>
                    </div>
                    <span style="font-size:0.82rem; font-weight:700; color:#FB7185;">{neg_count:,} <span style="color:#94A3B8; font-weight:500;">({neg_pct:.1f}%)</span></span>
                </div>
                <div style="display:flex; align-items:center; justify-content:space-between; padding:10px 12px; border-radius:10px; background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.06);">
                    <div style="display:flex; align-items:center; gap:9px;">
                        <span style="width:10px; height:10px; border-radius:3px; background:#F59E0B; box-shadow:0 0 10px #F59E0B;"></span>
                        <span style="font-size:0.82rem; color:#E2E8F0; font-weight:500;">Neutral (3★)</span>
                    </div>
                    <span style="font-size:0.82rem; font-weight:700; color:#FBBF24;">{neu_count:,} <span style="color:#94A3B8; font-weight:500;">({neu_pct:.1f}%)</span></span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:20px;'></div>", unsafe_allow_html=True)

    col_fric, col_gauge = st.columns([1.45, 1], gap="large")

    with col_fric:
        st.markdown('<div class="section-title">Top User Friction &amp; Critical Issues</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Pain points extracted from negative &amp; neutral reviews</div>', unsafe_allow_html=True)

        friction_rows = [
            ("Exit Load & Hidden Charges", exit_load_mentions, "Critical", "badge-critical"),
            ("Withdrawal & Redemption Delay", withdrawal_mentions, "Critical", "badge-critical"),
            ("Customer Support Response", support_mentions, "Warning", "badge-warn"),
            ("App Lag, Login & Glitches", app_bug_mentions, "Warning", "badge-warn"),
        ]
        items_html = "".join([
            f'<div class="friction-item"><div><div style="font-size:0.88rem;font-weight:600;color:#F8FAFC;">{label}</div><div style="font-size:0.76rem;color:#94A3B8;">Mentioned in {count} low-rating reviews</div></div><span class="{badge_cls}">{severity}</span></div>'
            for label, count, severity, badge_cls in friction_rows
        ])
        st.markdown(f'<div class="glass-surface">{items_html}</div>', unsafe_allow_html=True)

    with col_gauge:
        st.markdown('<div class="section-title">Overall Pulse Health</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Customer satisfaction score (4–5 star rate)</div>', unsafe_allow_html=True)

        cx, cy, gr = 140, 128, 92
        start_deg = 160
        sweep_deg = 220
        val_ratio = max(0.0, min(1.0, pos_pct / 100.0))
        end_deg = start_deg + sweep_deg * val_ratio

        def polar(deg):
            rad = math.radians(deg)
            return cx + gr * math.cos(rad), cy + gr * math.sin(rad)

        sx, sy = polar(start_deg)
        tx, ty = polar(start_deg + sweep_deg)
        ex, ey = polar(end_deg)

        large_arc_bg = 1 if sweep_deg > 180 else 0
        large_arc_val = 1 if (sweep_deg * val_ratio) > 180 else 0

        bg_path = f"M {sx:.1f} {sy:.1f} A {gr} {gr} 0 {large_arc_bg} 1 {tx:.1f} {ty:.1f}"
        val_path = f"M {sx:.1f} {sy:.1f} A {gr} {gr} 0 {large_arc_val} 1 {ex:.1f} {ey:.1f}"

        health_text = "Very Healthy" if pos_pct >= 80 else ("Moderate" if pos_pct >= 60 else "Needs Attention")
        arc_color = "#00E599" if pos_pct >= 80 else ("#F59E0B" if pos_pct >= 60 else "#F43F5E")

        st.markdown(f"""
        <div class="glass-surface" style="height:265px; display:flex; align-items:center; justify-content:center; position:relative;">
            <div style="position:absolute; width:170px; height:170px; border-radius:50%; background:radial-gradient(circle, rgba(0,229,153,0.16) 0%, transparent 70%); pointer-events:none;"></div>
            <svg width="280" height="210" viewBox="0 0 280 210" style="overflow:visible;">
                <defs>
                    <filter id="arcGlow" x="-30%" y="-30%" width="160%" height="160%">
                        <feGaussianBlur stdDeviation="5" result="blur"/>
                        <feMerge>
                            <feMergeNode in="blur"/>
                            <feMergeNode in="SourceGraphic"/>
                        </feMerge>
                    </filter>
                </defs>
                <path d="{bg_path}" fill="none" stroke="rgba(255,255,255,0.09)" stroke-width="10" stroke-linecap="round"/>
                <path d="{val_path}" fill="none" stroke="{arc_color}" stroke-width="10" stroke-linecap="round" filter="url(#arcGlow)"/>
                <circle cx="{ex:.1f}" cy="{ey:.1f}" r="8" fill="{arc_color}" stroke="#FFFFFF" stroke-width="3" filter="url(#arcGlow)"/>
                <text x="{cx}" y="{cy - 4}" text-anchor="middle" fill="#FFFFFF" font-size="40" font-weight="700" font-family="Inter" letter-spacing="-1">{pos_pct:.1f}%</text>
                <text x="{cx}" y="{cy + 26}" text-anchor="middle" fill="{arc_color}" font-size="14" font-weight="600" font-family="Inter">{health_text}</text>
            </svg>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# TAB 2: USER FEEDBACK
# ==========================================
with tab2:
    def get_tags(text):
        t = str(text).lower()
        tags = []
        if any(k in t for k in ["fee", "charge", "exit", "brokerage", "deduct"]): tags.append("#exitload")
        if any(k in t for k in ["ui", "app", "easy", "simple", "interface"]): tags.append("#usability")
        if any(k in t for k in ["crash", "slow", "lag", "bug", "error"]): tags.append("#performance")
        if any(k in t for k in ["support", "help", "service", "reply"]): tags.append("#support")
        if not tags: tags = ["#experience"]
        return tags[:2]

    fb_main, fb_side = st.columns([2.2, 1], gap="large")

    with fb_main:
        filter_col1, filter_col2 = st.columns([2, 1])
        with filter_col1:
            st.markdown('<div class="section-title">Verified Play Store Feedback</div>', unsafe_allow_html=True)
            st.markdown('<div class="section-sub">Filter reviews by star rating</div>', unsafe_allow_html=True)
        with filter_col2:
            selected_star = st.selectbox(
                "Filter", ["All Ratings", "5 Stars", "4 Stars", "3 Stars", "2 Stars", "1 Star"],
                label_visibility="collapsed"
            )

        filtered_df = df if selected_star == "All Ratings" else df[df["rating"] == int(selected_star[0])]
        st.markdown('<div class="fb-col-headers"><div>Message</div><div style="text-align:center;">Sentiment</div><div style="text-align:right;">Score</div></div>', unsafe_allow_html=True)

        for _, row in filtered_df.head(8).iterrows():
            user_name = str(row["user"])
            initials = "".join([w[0].upper() for w in user_name.split()[:2]]) or "U"
            msg = str(row["review_text"])
            if len(msg) > 125: msg = msg[:122] + "..."
            rating = int(row["rating"])

            if rating >= 4:
                pill_cls, score_val = "pill-green", f"{min(9.8, rating * 1.9 + 0.2):.1f}/10"
            elif rating == 3:
                pill_cls, score_val = "pill-yellow", "6.5/10"
            else:
                pill_cls, score_val = "pill-red", f"{max(1.8, rating * 1.9):.1f}/10"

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
            hole=0.72,
            marker=dict(colors=["#00D09C", "#6366F1", "#38BDF8", "#F43F5E"], line=dict(color="#050812", width=2)),
            textinfo="none",
            hovertemplate="<b>%{label}</b>: %{value} mentions (%{percent})<extra></extra>"
        )])
        fig_topic.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            hoverlabel=TOOLTIP_STYLE, height=190, margin=dict(l=8, r=8, t=10, b=10),
            showlegend=True, legend=dict(font=dict(size=10, color="#CBD5E1"), orientation="v", y=0.5)
        )
        st.plotly_chart(fig_topic, use_container_width=True, config=PLOTLY_CONFIG)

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
            line=dict(color="#00D09C", width=2.2, shape="spline"), marker=dict(size=5), name="Positive %",
            hovertemplate="<b>%{x}</b><br>Positive: %{y}%<extra></extra>"
        ))
        fig_trend.add_trace(go.Scatter(
            x=batch_labels, y=batch_neg, mode="lines+markers",
            line=dict(color="#F43F5E", width=2.0, shape="spline"), marker=dict(size=5), name="Negative %",
            hovertemplate="<b>%{x}</b><br>Negative: %{y}%<extra></extra>"
        ))
        fig_trend.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            hoverlabel=TOOLTIP_STYLE, height=160, margin=dict(l=8, r=8, t=10, b=18),
            showlegend=False,
            xaxis=dict(showgrid=False, tickfont=dict(size=10, color="#94A3B8")),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.06)", showticklabels=False)
        )
        st.plotly_chart(fig_trend, use_container_width=True, config=PLOTLY_CONFIG)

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
            exit_rate, cutoff_days = 1.0, 365
        elif fund_type == "Debt / Liquid Fund (0.5% < 7d)":
            exit_rate, cutoff_days = 0.5, 7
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
        fee_color = "#FB7185" if fee > 0 else "#00D09C"
        st.markdown(
            f'<div class="sim-hero-result"><div class="sim-primary-label">Estimated Exit Load</div><div class="sim-primary-val" style="color:{fee_color};">₹{fee:,.2f}</div><div class="sim-sub-row"><div><div class="sim-sub-label">Net Payout</div><div class="sim-sub-val" style="color:#00D09C;">₹{net:,.0f}</div></div><div><div class="sim-sub-label">Redemption</div><div class="sim-sub-val">₹{inv:,.0f}</div></div><div><div class="sim-sub-label">Holding Period</div><div class="sim-sub-val">{days} days</div></div></div></div>',
            unsafe_allow_html=True
        )

        st.markdown('<div class="section-title">Exit Load Cliff Timeline</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Shows when your redemption becomes 100% fee-free</div>', unsafe_allow_html=True)

        x_days = sorted(list(set([1, max(1, cutoff_days // 4), max(1, cutoff_days // 2), max(1, cutoff_days - 1), cutoff_days, max_slider])))
        y_fees = [(inv * (exit_rate / 100.0)) if d < cutoff_days else 0.0 for d in x_days]

        fig_cliff = go.Figure()
        fig_cliff.add_trace(go.Scatter(
            x=x_days, y=y_fees, mode="lines", name="Exit Load (₹)",
            line=dict(color="#6366F1", width=2.4, shape="hv"),
            fill="tozeroy", fillcolor="rgba(99, 102, 241, 0.14)",
            hovertemplate="Day %{x}<br>Fee: ₹%{y:,.0f}<extra></extra>"
        ))
        fig_cliff.add_trace(go.Scatter(
            x=[days], y=[fee], mode="markers+text", name="Your Selection",
            marker=dict(size=10, color="#00D09C", line=dict(color="#FFFFFF", width=2)),
            text=[f"Day {days}: ₹{fee:,.0f}"], textposition="top center",
            textfont=dict(color="#F8FAFC", size=11),
            hovertemplate="<b>Selected: Day %{x}</b><br>Fee: ₹%{y:,.0f}<extra></extra>"
        ))
        fig_cliff.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#94A3B8", family="Inter", size=11),
            hoverlabel=TOOLTIP_STYLE, height=235, margin=dict(l=14, r=14, t=26, b=14),
            showlegend=False,
            xaxis=dict(title="Holding Period (Days)", showgrid=False, zeroline=False, tickfont=dict(color="#94A3B8")),
            yaxis=dict(title="Exit Load (₹)", showgrid=True, gridcolor="rgba(255,255,255,0.06)", zeroline=False, tickfont=dict(color="#94A3B8"))
        )
        st.plotly_chart(fig_cliff, use_container_width=True, config=PLOTLY_CONFIG)

    with sim_right:
        scenarios = [30, 90, 180, 365] if cutoff_days >= 30 else [1, 3, 7, 30]
        rows_html = "".join([
            f'<tr class="{"active-row" if ((inv * (exit_rate / 100.0)) if sc_day < cutoff_days else 0.0) == 0 else ""}"><td>{sc_day} days</td><td style="text-align:right;">₹{((inv * (exit_rate / 100.0)) if sc_day < cutoff_days else 0.0):,.0f}</td></tr>'
            for sc_day in scenarios
        ])
        status_msg = (
            f"Wait <b>{days_left} more days</b> to save <b style='color:#00D09C;'>₹{fee:,.0f}</b> in exit load."
            if days_left > 0
            else "<b style='color:#00D09C;'>Fee-free redemption!</b> You have passed the exit load window."
        )
        st.markdown(
            f'<div class="glass-surface"><div class="section-title" style="margin-bottom:8px;">Compare Scenarios</div><table class="scenario-table"><thead><tr><th>Holding Period</th><th style="text-align:right;">Assumed Fee</th></tr></thead><tbody>{rows_html}</tbody></table><div class="sim-disclaimer">Illustrative calculation using a {exit_rate:.2g}% exit load before {cutoff_days} days, not an official Groww or mutual fund scheme rule.</div></div><div class="glass-surface"><div class="section-title" style="margin-bottom:6px;">Smart Redemption Insight</div><div style="font-size:0.83rem;color:#CBD5E1;line-height:1.55;">{status_msg}</div></div>',
            unsafe_allow_html=True
        )
