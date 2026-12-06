import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import os
import math
from datetime import date, timedelta

# ============================================================
# PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="Groww Review Pulse & Fee Inspector",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ============================================================
# THEME
# ============================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #080F1E;
    --surface: rgba(20, 34, 56, .78);
    --surface-2: rgba(16, 29, 49, .88);
    --border: rgba(148, 163, 184, .16);
    --white: #F4F7FB;
    --muted: #94A3B8;
    --muted-2: #64748B;
    --green: #34D399;
    --green-soft: rgba(52, 211, 153, .12);
    --lavender: #A5B4FC;
    --amber: #FBBF75;
    --red: #FB7185;
}
.stApp {
    background: radial-gradient(ellipse at 12% 0%, rgba(52,211,153,.055), transparent 32%),
                radial-gradient(ellipse at 92% 8%, rgba(165,180,252,.07), transparent 34%),
                #080F1E;
    color: var(--white);
    font-family: Inter, sans-serif;
}
.block-container { max-width: 1440px; padding-top: 2rem; padding-bottom: 3rem; }
#MainMenu, footer, header {visibility: hidden;}
h1,h2,h3,h4,p,span,label,div { font-family: Inter, sans-serif; }
.hero-header,.kpi-card,.glass-surface,.sim-card,.result-card,.comparison-card,.insight-card {
    background: linear-gradient(145deg, rgba(20,34,56,.88), rgba(13,25,43,.82));
    border: 1px solid var(--border);
    border-radius: 16px;
    box-shadow: 0 12px 30px rgba(0,0,0,.18), inset 0 1px 0 rgba(255,255,255,.035);
}
.hero-header { padding: 20px 24px; margin-bottom: 18px; display:flex; justify-content:space-between; align-items:center; gap:16px; }
.hero-title { color:#F8FAFC; font-size:1.35rem; font-weight:750; letter-spacing:-.035em; }
.hero-sub { color:var(--muted); font-size:.82rem; margin-top:5px; }
.hero-badge { color:#A7F3D0; background:rgba(52,211,153,.09); border:1px solid rgba(52,211,153,.22); padding:7px 12px; border-radius:30px; font-size:.72rem; white-space:nowrap; }
.kpi-card { padding:17px 19px; margin-bottom:15px; }
.kpi-label { color:var(--muted); font-size:.7rem; text-transform:uppercase; letter-spacing:.07em; font-weight:650; }
.kpi-value { color:var(--white); font-size:1.8rem; font-weight:750; margin-top:8px; }
.kpi-delta { color:var(--muted-2); font-size:.74rem; margin-top:4px; }
.insight-banner { display:flex; flex-wrap:wrap; justify-content:space-between; gap:12px; padding:12px 16px; margin:5px 0 22px; background:rgba(20,34,56,.62); border:1px solid var(--border); border-left:3px solid var(--green); border-radius:12px; color:var(--muted); font-size:.78rem; }
.insight-banner b { color:var(--white); }
.section-title { color:var(--white); font-size:.98rem; font-weight:700; margin:0 0 4px; }
.section-sub { color:var(--muted-2); font-size:.77rem; margin-bottom:13px; }
.glass-surface { padding:18px 20px; margin-bottom:15px; }
.stTabs [data-baseweb="tab-list"] { gap:25px; border-bottom:1px solid var(--border); }
.stTabs [data-baseweb="tab"] { color:var(--muted)!important; background:transparent!important; font-size:.88rem; padding:10px 3px 13px!important; }
.stTabs [aria-selected="true"] { color:var(--white)!important; border-bottom:2px solid var(--green)!important; }
.stTabs [data-baseweb="tab-highlight"] { background:var(--green)!important; }
div[data-baseweb="select"] > div, div[data-testid="stNumberInput"] input {
    background:#101D31!important; color:var(--white)!important;
    border:1px solid rgba(148,163,184,.2)!important; border-radius:10px!important;
    min-height:43px;
}
div[data-baseweb="select"] span, div[data-testid="stNumberInput"] input { color:var(--white)!important; }
.stSelectbox label,.stNumberInput label,.stSlider label,.stDateInput label { color:#B6C2D2!important; font-size:.8rem!important; font-weight:550!important; }
.stSlider [data-baseweb="slider"] div[role="slider"] { background:var(--green)!important; border-color:var(--green)!important; }
.stSlider [data-baseweb="slider"] div[data-testid="stSliderTrack"] { background:rgba(52,211,153,.24)!important; }
.stSlider [data-baseweb="slider"] div[data-testid="stSliderProgress"] { background:var(--green)!important; }
.stDateInput input { background:#101D31!important; color:var(--white)!important; border-radius:10px!important; }
div[data-testid="stPlotlyChart"] { border:1px solid var(--border); border-radius:14px; padding:8px; background:rgba(20,34,56,.48); }
.kpi-card:hover,.sim-card:hover,.comparison-card:hover { border-color:rgba(52,211,153,.28); }
.metric-label { color:var(--muted); text-transform:uppercase; letter-spacing:.06em; font-size:.68rem; font-weight:650; }
.metric-value { color:var(--white); font-size:1.35rem; font-weight:750; margin-top:7px; }
.small-muted { color:var(--muted-2); font-size:.73rem; }
.sim-header { display:flex; justify-content:space-between; align-items:flex-start; gap:15px; padding:20px 22px; margin-bottom:18px; }
.live-pill { display:inline-flex; align-items:center; gap:7px; color:#A7F3D0; background:rgba(52,211,153,.09); border:1px solid rgba(52,211,153,.22); padding:7px 11px; border-radius:30px; font-size:.72rem; white-space:nowrap; }
.live-dot { width:7px; height:7px; border-radius:50%; background:var(--green); }
.sim-card { padding:20px; height:100%; }
.sim-card-title { color:var(--white); font-weight:700; font-size:.92rem; margin-bottom:4px; }
.sim-card-sub { color:var(--muted-2); font-size:.74rem; margin-bottom:18px; }
.result-card { padding:22px; margin-bottom:15px; border-color:rgba(52,211,153,.25); background:linear-gradient(145deg,rgba(24,52,59,.72),rgba(16,29,49,.92)); }
.result-label { color:#A7F3D0; text-transform:uppercase; letter-spacing:.075em; font-size:.7rem; font-weight:700; }
.result-number { color:var(--green); font-size:2.25rem; font-weight:800; letter-spacing:-.05em; margin:7px 0 18px; }
.result-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:10px; padding-top:15px; border-top:1px solid var(--border); }
.result-metric { min-width:0; }
.result-metric .v { color:var(--white); font-size:1rem; font-weight:700; margin-top:5px; }
.breakdown-row { display:flex; justify-content:space-between; gap:10px; padding:10px 0; border-bottom:1px solid rgba(148,163,184,.1); color:#CBD5E1; font-size:.79rem; }
.breakdown-row:last-child { border-bottom:0; }
.breakdown-row strong { color:var(--white); text-align:right; }
.comparison-card { padding:14px 15px; margin-bottom:10px; }
.comparison-card.active { border-color:rgba(52,211,153,.55); background:rgba(52,211,153,.075); }
.comparison-top { display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:11px; }
.comparison-days { color:var(--white); font-size:.88rem; font-weight:700; }
.comparison-tag { color:#A7F3D0; background:rgba(52,211,153,.1); border-radius:20px; padding:4px 8px; font-size:.65rem; font-weight:650; }
.comparison-values { display:grid; grid-template-columns:1fr 1fr; gap:8px; }
.comparison-values span { display:block; color:var(--muted-2); font-size:.65rem; margin-bottom:4px; }
.comparison-values b { color:var(--white); font-size:.9rem; }
.timeline-wrap { padding:20px; background:rgba(20,34,56,.68); border:1px solid var(--border); border-radius:15px; margin:12px 0 16px; }
.timeline-track { display:flex; height:12px; border-radius:20px; overflow:hidden; background:rgba(148,163,184,.12); margin:18px 0 12px; }
.timeline-fee { background:#FBBF75; }
.timeline-free { background:#34D399; }
.timeline-legend { display:flex; flex-wrap:wrap; gap:18px; color:var(--muted); font-size:.72rem; }
.legend-dot { width:8px; height:8px; display:inline-block; border-radius:50%; margin-right:6px; }
.timeline-stats { display:grid; grid-template-columns:repeat(4,1fr); gap:10px; margin-top:18px; }
.timeline-stat { padding:11px; border-radius:10px; background:rgba(255,255,255,.025); border:1px solid rgba(148,163,184,.09); }
.timeline-stat .v { color:var(--white); font-size:.95rem; font-weight:700; margin-top:5px; }
.insight-card { padding:18px 20px; margin-top:14px; border-left:3px solid var(--green); }
.insight-heading { color:var(--white); font-size:.9rem; font-weight:700; margin-bottom:7px; }
.insight-copy { color:#B8C5D5; font-size:.79rem; line-height:1.6; }
.friction-item { display:flex; justify-content:space-between; align-items:center; gap:10px; padding:12px 0; border-bottom:1px solid rgba(148,163,184,.1); }
.friction-item:last-child { border-bottom:0; }
.badge-critical,.badge-warn { padding:4px 9px; border-radius:7px; font-size:.68rem; font-weight:650; }
.badge-critical { color:#FDA4AF; background:rgba(251,113,133,.1); border:1px solid rgba(251,113,133,.2); }
.badge-warn { color:#FBBF75; background:rgba(251,191,117,.1); border:1px solid rgba(251,191,117,.2); }
.fb-row { display:grid; grid-template-columns:1fr 70px 65px; gap:12px; align-items:center; padding:13px 15px; margin-bottom:9px; border:1px solid var(--border); border-radius:12px; background:rgba(20,34,56,.7); }
.fb-name { color:var(--white); font-size:.83rem; font-weight:650; }
.fb-msg { color:var(--muted); font-size:.77rem; margin-top:4px; }
.fb-tag { display:inline-block; color:var(--muted); background:rgba(255,255,255,.04); padding:3px 7px; border-radius:5px; font-size:.65rem; margin:5px 4px 0 0; }
.issue-row { margin-bottom:12px; }
.issue-label { display:flex; justify-content:space-between; color:#CBD5E1; font-size:.75rem; margin-bottom:5px; }
.issue-bar-bg { height:6px; background:rgba(255,255,255,.07); border-radius:20px; overflow:hidden; }
.issue-bar-fill { height:100%; background:var(--green); border-radius:20px; }
@media(max-width:750px) {
 .sim-header { flex-direction:column; }
 .result-grid,.timeline-stats { grid-template-columns:repeat(2,1fr); }
 .fb-row { grid-template-columns:1fr 50px; }
 .fb-row .fb-score { display:none; }
}
</style>
""", unsafe_allow_html=True)

PLOTLY_CONFIG = {"displayModeBar": False}
PLOT_FONT = "Inter"

def chart_layout(fig, height=280, showlegend=False):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family=PLOT_FONT, color="#94A3B8", size=11),
        hoverlabel=dict(bgcolor="#101D31", bordercolor="#334155",
                        font=dict(family=PLOT_FONT, color="#F8FAFC")),
        margin=dict(l=12, r=12, t=18, b=12),
        height=height,
        showlegend=showlegend,
    )
    return fig

# ============================================================
# DATA LOADING
# ============================================================
@st.cache_data
def load_reviews():
    file_path = "groww_reviews.csv"
    if os.path.exists(file_path):
        data = pd.read_csv(file_path)
        col_map = {}
        for col in data.columns:
            low = col.lower().strip()
            if low in ["score", "rating", "stars"]:
                col_map[col] = "rating"
            elif low in ["content", "review_text", "review", "text", "comment"]:
                col_map[col] = "review_text"
            elif low in ["username", "user", "author", "name"]:
                col_map[col] = "user"
        data = data.rename(columns=col_map)
        if "rating" not in data.columns:
            data["rating"] = 5
        if "review_text" not in data.columns:
            data["review_text"] = "No review text available."
        if "user" not in data.columns:
            data["user"] = "Play Store User"
        data["rating"] = pd.to_numeric(data["rating"], errors="coerce").fillna(5).astype(int).clip(1, 5)
        data["review_text"] = data["review_text"].fillna("").astype(str)
        data["user"] = data["user"].fillna("Play Store User").astype(str)
        return data, True

    sample = pd.DataFrame({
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
    return sample, False

df, file_found = load_reviews()
total_reviews = len(df)
avg_rating = df["rating"].mean() if total_reviews else 0
pos_count = int((df["rating"] >= 4).sum())
neu_count = int((df["rating"] == 3).sum())
neg_count = int((df["rating"] <= 2).sum())
pos_pct = pos_count / total_reviews * 100 if total_reviews else 0
neg_pct = neg_count / total_reviews * 100 if total_reviews else 0
neu_pct = neu_count / total_reviews * 100 if total_reviews else 0
all_text = df["review_text"].str.lower()
low_reviews = df.loc[df["rating"] <= 3, "review_text"].str.lower()

exit_load_mentions = int(low_reviews.str.contains("charge|fee|exit|brokerage|deduct", na=False).sum())
withdrawal_mentions = int(low_reviews.str.contains("withdraw|redeem|bank|money|delay", na=False).sum())
support_mentions = int(low_reviews.str.contains("support|customer|reply|help|call", na=False).sum())
app_bug_mentions = int(low_reviews.str.contains("bug|crash|slow|login|error|glitch", na=False).sum())

# ============================================================
# APP HEADER + KPIs
# ============================================================
st.markdown(f"""
<div class="hero-header">
 <div>
  <div class="hero-title">Groww Review Pulse &amp; Fee Inspector</div>
  <div class="hero-sub">Play Store sentiment analytics · Mutual fund experience &amp; exit-load transparency</div>
 </div>
 <div class="hero-badge">{total_reviews:,} Reviews</div>
</div>
""", unsafe_allow_html=True)

k1, k2, k3, k4 = st.columns(4, gap="medium")
kpi_data = [
    ("Total Reviews", f"{total_reviews:,}", "Play Store dataset"),
    ("Average Rating", f"{avg_rating:.2f} / 5", "Mean user rating"),
    ("Positive Sentiment", f"{pos_pct:.1f}%", f"{pos_count:,} reviews · 4–5 stars"),
    ("Negative Sentiment", f"{neg_pct:.1f}%", f"{neg_count:,} reviews · 1–2 stars"),
]
for col, (label, value, sub) in zip([k1, k2, k3, k4], kpi_data):
    with col:
        st.markdown(f"""
        <div class="kpi-card">
         <div class="kpi-label">{label}</div>
         <div class="kpi-value">{value}</div>
         <div class="kpi-delta">{sub}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown(f"""
<div class="insight-banner">
 <span>● Satisfaction: <b>{pos_pct:.1f}%</b></span>
 <span>● Fee concerns in low-rated reviews: <b>{exit_load_mentions}</b></span>
 <span>● Withdrawal friction: <b>{withdrawal_mentions}</b></span>
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs([
    "Analytics Overview", "User Feedback", "Exit Load Intelligence"
])

# ============================================================
# TAB 1: ANALYTICS OVERVIEW
# ============================================================
with tab1:
    left, right = st.columns([1.45, 1], gap="large")
    with left:
        st.markdown('<div class="section-title">Rating Distribution</div><div class="section-sub">Review volume across star ratings</div>', unsafe_allow_html=True)
        rating_counts = df["rating"].value_counts().reindex([1, 2, 3, 4, 5], fill_value=0)
        fig = go.Figure(go.Bar(
            x=[f"{i} Star" for i in rating_counts.index],
            y=rating_counts.values,
            marker=dict(color=["#64748B", "#94A3B8", "#A5B4FC", "#6EE7B7", "#34D399"]),
            text=rating_counts.values, textposition="outside",
            hovertemplate="%{x}<br>Reviews: %{y}<extra></extra>"
        ))
        fig.update_yaxes(showgrid=True, gridcolor="rgba(148,163,184,.10)", zeroline=False)
        fig.update_xaxes(showgrid=False)
        chart_layout(fig, 300)
        st.plotly_chart(fig, use_container_width=True, config=PLOTLY_CONFIG)

    with right:
        st.markdown('<div class="section-title">Sentiment Breakdown</div><div class="section-sub">Share of positive, neutral and negative reviews</div>', unsafe_allow_html=True)
        fig = go.Figure(go.Pie(
            labels=["Positive", "Neutral", "Negative"],
            values=[pos_count, neu_count, neg_count],
            hole=.72,
            marker=dict(colors=["#34D399", "#FBBF75", "#FB7185"],
                        line=dict(color="#080F1E", width=3)),
            textinfo="none",
            hovertemplate="%{label}: %{value} (%{percent})<extra></extra>"
        ))
        fig.update_layout(legend=dict(font=dict(color="#CBD5E1", size=10), orientation="h", y=-.05))
        chart_layout(fig, 300, True)
        st.plotly_chart(fig, use_container_width=True, config=PLOTLY_CONFIG)

    left2, right2 = st.columns([1.45, 1], gap="large")
    with left2:
        st.markdown('<div class="section-title">Top User Friction &amp; Critical Issues</div><div class="section-sub">Topics detected in neutral and negative reviews</div>', unsafe_allow_html=True)
        friction_rows = [
            ("Exit Load & Hidden Charges", exit_load_mentions, "Critical", "badge-critical"),
            ("Withdrawal & Redemption Delay", withdrawal_mentions, "Critical", "badge-critical"),
            ("Customer Support Response", support_mentions, "Warning", "badge-warn"),
            ("App Lag, Login & Glitches", app_bug_mentions, "Warning", "badge-warn"),
        ]
        rows = "".join(
            f'<div class="friction-item"><div><b style="color:#F4F7FB;font-size:.83rem">{name}</b><div class="small-muted">Mentioned in {count} low-rating reviews</div></div><span class="{cls}">{severity}</span></div>'
            for name, count, severity, cls in friction_rows
        )
        st.markdown(f'<div class="glass-surface">{rows}</div>', unsafe_allow_html=True)
    with right2:
        st.markdown('<div class="section-title">Overall Pulse Health</div><div class="section-sub">Positive review rate (4–5 stars)</div>', unsafe_allow_html=True)
        health = "Very Healthy" if pos_pct >= 80 else ("Moderate" if pos_pct >= 60 else "Needs Attention")
        color = "#34D399" if pos_pct >= 80 else ("#FBBF75" if pos_pct >= 60 else "#FB7185")
        fig = go.Figure(go.Indicator(
            mode="gauge+number", value=pos_pct,
            number={"suffix": "%", "font": {"color": "#F4F7FB", "size": 34}},
            gauge={"axis": {"range": [0, 100], "tickcolor": "#64748B"},
                   "bar": {"color": color}, "bgcolor": "rgba(148,163,184,.10)",
                   "borderwidth": 0,
                   "steps": [{"range": [0, 60], "color": "rgba(251,113,133,.08)"},
                             {"range": [60, 80], "color": "rgba(251,191,117,.08)"},
                             {"range": [80, 100], "color": "rgba(52,211,153,.08)"}]}
        ))
        chart_layout(fig, 245)
        fig.update_layout(margin=dict(l=22, r=22, t=25, b=0))
        st.plotly_chart(fig, use_container_width=True, config=PLOTLY_CONFIG)
        st.markdown(f'<div style="text-align:center;color:{color};font-weight:700">{health}</div>', unsafe_allow_html=True)

# ============================================================
# TAB 2: USER FEEDBACK
# ============================================================
with tab2:
    fb_main, fb_side = st.columns([2.1, 1], gap="large")
    with fb_main:
        f1, f2 = st.columns([2, 1])
        with f1:
            st.markdown('<div class="section-title">Verified Play Store Feedback</div><div class="section-sub">Explore reviews by rating</div>', unsafe_allow_html=True)
        with f2:
            selected_star = st.selectbox("Filter reviews", ["All Ratings", "5 Stars", "4 Stars", "3 Stars", "2 Stars", "1 Star"], label_visibility="collapsed")
        filtered = df if selected_star == "All Ratings" else df[df["rating"] == int(selected_star[0])]
        for _, row in filtered.head(20).iterrows():
            username = str(row["user"])
            msg = str(row["review_text"])
            rating = int(row["rating"])
            tags = []
            lower = msg.lower()
            if any(k in lower for k in ["fee", "charge", "exit", "brokerage"]): tags.append("#exitload")
            if any(k in lower for k in ["ui", "app", "easy", "simple"]): tags.append("#usability")
            if any(k in lower for k in ["crash", "slow", "lag", "bug", "error"]): tags.append("#performance")
            if any(k in lower for k in ["support", "help", "service", "reply"]): tags.append("#support")
            if not tags: tags = ["#experience"]
            score = min(9.8, rating * 1.9 + .2)
            pill = "#34D399" if rating >= 4 else ("#FBBF75" if rating == 3 else "#FB7185")
            st.markdown(f"""
            <div class="fb-row">
             <div><div class="fb-name">{username}</div><div class="fb-msg">{msg[:240]}</div>
              <div>{" ".join(f'<span class="fb-tag">{tag}</span>' for tag in tags[:2])}</div></div>
             <div style="text-align:center;color:{pill};font-weight:700">{rating} ★</div>
             <div class="fb-score" style="text-align:right;color:#CBD5E1;font-size:.8rem">{score:.1f}/10</div>
            </div>
            """, unsafe_allow_html=True)

    with fb_side:
        st.markdown('<div class="section-title">Topic Breakdown</div><div class="section-sub">Keyword mentions across reviews</div>', unsafe_allow_html=True)
        topics = {
            "Usability": int(all_text.str.contains("ui|app|easy|simple|interface|good|best", na=False).sum()),
            "Exit Load": int(all_text.str.contains("fee|charge|exit|brokerage|deduct", na=False).sum()),
            "Performance": int(all_text.str.contains("crash|slow|lag|bug|error|glitch", na=False).sum()),
            "Support": int(all_text.str.contains("support|help|service|reply", na=False).sum()),
        }
        fig = go.Figure(go.Pie(labels=list(topics), values=list(topics.values()), hole=.68,
                               marker=dict(colors=["#34D399", "#A5B4FC", "#94A3B8", "#FBBF75"])))
        fig.update_traces(textinfo="none")
        chart_layout(fig, 220, True)
        fig.update_layout(legend=dict(font=dict(color="#CBD5E1", size=10), orientation="v", x=1, y=.5))
        st.plotly_chart(fig, use_container_width=True, config=PLOTLY_CONFIG)

        st.markdown('<div class="section-title">Top Issues</div><div class="section-sub">Mentions among low-rated reviews</div>', unsafe_allow_html=True)
        denom = max(1, len(low_reviews))
        for label, count in [("Exit Load & Fees", exit_load_mentions), ("Withdrawal Delays", withdrawal_mentions), ("App Lag & Glitches", app_bug_mentions)]:
            pct = min(100, count / denom * 100)
            st.markdown(f"""
            <div class="issue-row"><div class="issue-label"><span>{label}</span><span>{pct:.0f}%</span></div>
             <div class="issue-bar-bg"><div class="issue-bar-fill" style="width:{pct}%"></div></div>
            </div>
            """, unsafe_allow_html=True)

# ============================================================
# TAB 3: EXIT LOAD CALCULATOR — REDESIGNED
# ============================================================
with tab3:
    st.markdown("""
    <div class="hero-header sim-header">
      <div>
       <div class="hero-title">Exit Load Calculator</div>
       <div class="hero-sub">Estimate redemption charges, compare holding periods and identify when your investment becomes exit-load-free.</div>
      </div>
      <div class="live-pill"><span class="live-dot"></span> Live calculation</div>
    </div>
    """, unsafe_allow_html=True)

    # All calculator inputs are kept in one place so every output uses the same values.
    input_col, output_col = st.columns([.92, 1.45], gap="large")

    with input_col:
        st.markdown("""
        <div class="sim-card">
         <div class="sim-card-title">Investment details</div>
         <div class="sim-card-sub">Adjust the values to calculate your estimated exit load.</div>
        """, unsafe_allow_html=True)

        fund_type = st.selectbox(
            "Fund category",
            ["Equity Mutual Fund (1% before 365 days)",
             "Debt / Liquid Fund (0.5% before 7 days)",
             "Custom rule"],
            key="exit_fund_type"
        )

        if fund_type.startswith("Equity"):
            default_rate, default_cutoff = 1.0, 365
            rate = default_rate
            cutoff_days = default_cutoff
            st.caption("Illustrative preset: 1% charge when redeemed before 365 days.")
        elif fund_type.startswith("Debt"):
            default_rate, default_cutoff = 0.5, 7
            rate = default_rate
            cutoff_days = default_cutoff
            st.caption("Illustrative preset: 0.5% charge when redeemed before 7 days.")
        else:
            rate = st.slider("Exit load rate (%)", 0.0, 5.0, 1.0, 0.1, key="custom_exit_rate")
            cutoff_days = st.slider("Exit load period (days)", 1, 730, 365, 1, key="custom_exit_period")

        st.markdown("<div style='height:5px'></div>", unsafe_allow_html=True)
        redemption_amount = st.number_input(
            "Redemption amount (₹)", min_value=1000, max_value=10000000,
            value=50000, step=1000, key="exit_redemption"
        )
        max_holding = max(730, cutoff_days + 365)
        holding_days = st.slider(
            "Current holding period (days)", min_value=1, max_value=max_holding,
            value=min(90, max_holding), step=1, key="exit_holding_days"
        )
        investment_date = st.date_input(
            "Investment start date",
            value=date.today() - timedelta(days=holding_days),
            key="exit_investment_date",
            help="Used to display an estimated calendar timeline. The holding-period slider remains the calculation input."
        )
        st.markdown("</div>", unsafe_allow_html=True)

    # Centralized fee logic: a charge applies strictly before the threshold.
    def calculate_exit_load(amount, exit_rate, held_days, threshold_days):
        fee_amount = amount * (exit_rate / 100.0) if held_days < threshold_days else 0.0
        payout = amount - fee_amount
        return fee_amount, payout

    fee, net_payout = calculate_exit_load(
        redemption_amount, rate, holding_days, cutoff_days
    )
    remaining_days = max(0, cutoff_days - holding_days)
    threshold_date = investment_date + timedelta(days=cutoff_days)
    current_date_estimate = investment_date + timedelta(days=holding_days)
    is_fee_free = holding_days >= cutoff_days
    fee_color = "#34D399" if is_fee_free else "#FBBF75"

    with output_col:
        st.markdown(f"""
        <div class="result-card">
          <div class="result-label">Estimated exit load</div>
          <div class="result-number" style="color:{fee_color}">₹{fee:,.2f}</div>
          <div class="result-grid">
            <div class="result-metric"><div class="metric-label">Net payout</div><div class="v">₹{net_payout:,.2f}</div></div>
            <div class="result-metric"><div class="metric-label">Redemption amount</div><div class="v">₹{redemption_amount:,.0f}</div></div>
            <div class="result-metric"><div class="metric-label">Holding period</div><div class="v">{holding_days:,} days</div></div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="sim-card-title">Calculation breakdown</div><div class="sim-card-sub">How the estimated charge is calculated</div>', unsafe_allow_html=True)
        condition_text = (
            f"Your holding period ({holding_days} days) has reached the threshold."
            if is_fee_free else
            f"Your holding period ({holding_days} days) is below the {cutoff_days}-day threshold."
        )
        fee_formula = f"₹{redemption_amount:,.2f} × {rate:g}%"
        st.markdown(f"""
        <div class="glass-surface">
          <div class="breakdown-row"><span>Redemption amount</span><strong>₹{redemption_amount:,.2f}</strong></div>
          <div class="breakdown-row"><span>Applicable exit-load rate</span><strong>{rate:g}%</strong></div>
          <div class="breakdown-row"><span>Exit-load period</span><strong>{cutoff_days:,} days</strong></div>
          <div class="breakdown-row"><span>Eligibility check</span><strong style="color:{fee_color}">{'Fee-free' if is_fee_free else 'Charge applies'}</strong></div>
          <div class="breakdown-row"><span>Fee calculation</span><strong>{'₹0.00' if is_fee_free else fee_formula}</strong></div>
          <div class="breakdown-row"><span>Estimated exit load</span><strong style="color:{fee_color}">₹{fee:,.2f}</strong></div>
          <div class="breakdown-row"><span>Estimated net payout</span><strong style="color:#34D399">₹{net_payout:,.2f}</strong></div>
          <div class="small-muted" style="padding-top:10px">{condition_text}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

    # --------------------------------------------------------
    # HOLDING PERIOD COMPARISON
    # --------------------------------------------------------
    st.markdown('<div class="section-title">Compare holding periods</div><div class="section-sub">See how the exit load and estimated payout change as you hold the investment longer.</div>', unsafe_allow_html=True)

    if cutoff_days >= 30:
        comparison_days = sorted(set([30, 90, 180, cutoff_days - 1, cutoff_days, cutoff_days + 30, holding_days]))
    else:
        comparison_days = sorted(set([1, 3, max(1, cutoff_days - 1), cutoff_days, cutoff_days + 7, holding_days]))
    comparison_days = [d for d in comparison_days if d >= 1]
    comparison_days = comparison_days[:8]

    cols = st.columns(min(4, len(comparison_days)), gap="medium")
    for index, comp_day in enumerate(comparison_days):
        comp_fee, comp_net = calculate_exit_load(
            redemption_amount, rate, comp_day, cutoff_days
        )
        threshold_card = comp_day == cutoff_days
        current_card = comp_day == holding_days
        tag = "Fee-free threshold" if threshold_card else ("Current selection" if current_card else ("Fee-free" if comp_fee == 0 else "Exit load applies"))
        with cols[index % len(cols)]:
            st.markdown(f"""
            <div class="comparison-card {'active' if (threshold_card or current_card) else ''}">
             <div class="comparison-top">
              <div class="comparison-days">{comp_day:,} days</div>
              <div class="comparison-tag">{tag}</div>
             </div>
             <div class="comparison-values">
              <div><span>Exit load</span><b style="color:{'#34D399' if comp_fee == 0 else '#FBBF75'}">₹{comp_fee:,.0f}</b></div>
              <div><span>Net payout</span><b>₹{comp_net:,.0f}</b></div>
             </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="small-muted" style="margin:4px 0 18px;line-height:1.6">
      Comparison note: charges remain the same for holding periods that are all below the threshold because this illustrative rule applies a fixed percentage to the redemption amount, rather than reducing the fee day by day. Once the holding period reaches {cutoff_days:,} days, the estimated exit load becomes zero.
    </div>
    """, unsafe_allow_html=True)

    # --------------------------------------------------------
    # HORIZONTAL MILESTONE TIMELINE
    # --------------------------------------------------------
    st.markdown('<div class="section-title">Exit-load timeline</div><div class="section-sub">A simple view of the charge period and the fee-free milestone.</div>', unsafe_allow_html=True)

    # Visual progress is capped at the threshold; fee applies strictly before it.
    progress = min(100.0, holding_days / max(1, cutoff_days) * 100)
    fee_period_width = 70 if not is_fee_free else 0
    free_period_width = 30 if not is_fee_free else 100
    if is_fee_free:
        fee_period_width = 70
        free_period_width = 30

    # Position the marker along a track that includes the threshold and a small
    # post-threshold region, so the current selection remains visible after cutoff.
    display_span = max(cutoff_days * 1.25, holding_days * 1.05, 1)
    marker_pct = min(100, holding_days / display_span * 100)
    threshold_pct = min(100, cutoff_days / display_span * 100)
    track_html = f"""
    <div class="timeline-wrap">
      <div style="display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap">
       <div style="color:#F4F7FB;font-size:.83rem;font-weight:700">Investment holding journey</div>
       <div style="color:#94A3B8;font-size:.72rem">Threshold: {cutoff_days:,} days</div>
      </div>
      <div style="position:relative;margin-top:24px;padding-top:3px">
       <div class="timeline-track">
        <div class="timeline-fee" style="width:{threshold_pct:.2f}%"></div>
        <div class="timeline-free" style="width:{100-threshold_pct:.2f}%"></div>
       </div>
       <div style="position:absolute;left:{marker_pct:.2f}%;top:-12px;transform:translateX(-50%);text-align:center;white-space:nowrap">
        <div style="width:3px;height:26px;background:#F4F7FB;margin:auto;border-radius:3px"></div>
        <div style="font-size:.66rem;color:#F4F7FB;font-weight:700;margin-top:4px">You are here</div>
       </div>
       <div style="position:absolute;left:{threshold_pct:.2f}%;top:-12px;transform:translateX(-50%);text-align:center;white-space:nowrap">
        <div style="width:2px;height:25px;background:#34D399;margin:auto;border-radius:3px"></div>
        <div style="font-size:.66rem;color:#A7F3D0;font-weight:700;margin-top:4px">Fee-free</div>
       </div>
      </div>
      <div class="timeline-legend">
       <span><i class="legend-dot" style="background:#FBBF75"></i>Exit load applies</span>
       <span><i class="legend-dot" style="background:#34D399"></i>Fee-free period</span>
       <span><i class="legend-dot" style="background:#F4F7FB"></i>Current holding period</span>
      </div>
      <div class="timeline-stats">
       <div class="timeline-stat"><div class="metric-label">Start date</div><div class="v">{investment_date.strftime('%d %b %Y')}</div></div>
       <div class="timeline-stat"><div class="metric-label">Current holding</div><div class="v">{holding_days:,} days</div></div>
       <div class="timeline-stat"><div class="metric-label">Fee-free threshold</div><div class="v">Day {cutoff_days:,}</div></div>
       <div class="timeline-stat"><div class="metric-label">{'Days beyond threshold' if is_fee_free else 'Days remaining'}</div><div class="v">{(holding_days-cutoff_days) if is_fee_free else remaining_days:,} days</div></div>
      </div>
      <div class="small-muted" style="margin-top:12px">Estimated threshold date: <b style="color:#DCE5F0">{threshold_date.strftime('%d %b %Y')}</b>. Current date implied by the selected start date and holding period: {current_date_estimate.strftime('%d %b %Y')}.</div>
    </div>
    """
    st.markdown(track_html, unsafe_allow_html=True)

    # --------------------------------------------------------
    # SMART REDEMPTION INSIGHT
    # --------------------------------------------------------
    st.markdown('<div class="section-title">Smart redemption insight</div><div class="section-sub">A recommendation based on the selected amount, rule and holding period.</div>', unsafe_allow_html=True)

    if is_fee_free:
        insight_title = "You are past the exit-load threshold"
        insight_text = (
            f"Based on the selected rule, the estimated exit load is ₹0 because your holding period of "
            f"{holding_days:,} days has reached or passed the {cutoff_days:,}-day threshold. "
            f"Your estimated payout is ₹{net_payout:,.2f}, before any other taxes, charges or scheme-specific adjustments."
        )
        saving_text = "₹0 additional exit-load savings from waiting"
        insight_color = "#34D399"
    else:
        insight_title = f"Consider waiting {remaining_days:,} more days"
        insight_text = (
            f"If the selected rule remains applicable and you wait until day {cutoff_days:,}, "
            f"the estimated exit load could reduce from ₹{fee:,.2f} to ₹0. "
            f"That represents a potential exit-load saving of ₹{fee:,.2f}. "
            f"Compare this benefit with your liquidity needs and investment goals before deciding."
        )
        saving_text = f"Potential fee saving: ₹{fee:,.2f}"
        insight_color = "#FBBF75"

    st.markdown(f"""
    <div class="insight-card">
      <div class="insight-heading">{insight_title}</div>
      <div class="insight-copy">{insight_text}</div>
      <div style="margin-top:12px;color:{insight_color};font-weight:750;font-size:.86rem">{saving_text}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="small-muted" style="line-height:1.6;margin-top:14px">
      <b>Important:</b> This calculator is an educational estimator. Preset and custom rules are illustrative inputs, not verified rules for any specific Groww product or mutual fund scheme. Actual exit loads can vary by scheme, units, investment date, redemption type and applicable scheme documents. Check the fund's official SID/KIM or AMC information before redeeming. This estimate excludes taxes and other charges.
    </div>
    """, unsafe_allow_html=True)

