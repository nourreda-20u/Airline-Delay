from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

# =============================================================================
# Page Config
# =============================================================================
st.set_page_config(
    page_title="Airline Delays 2015 | Apache Spark Analytics",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =============================================================================
# Calm Editorial Theme CSS — #F4F0EB · #D5B0B0 · #3B3B5E · #1A1D46
# =============================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&family=JetBrains+Mono:wght@500;600&display=swap');

    :root {
        --bg-cream: #F4F0EB;
        --bg-sand: #ECE5DD;
        --bg-card: #FFFFFF;
        --rose: #D5B0B0;
        --rose-deep: #A87373;
        --rose-soft: #F7ECEC;
        --slate: #3B3B5E;
        --navy: #1A1D46;
        --text-muted: #67657C;
        --border-soft: #E5DDD5;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        color: var(--navy);
    }

    .stApp {
        background-color: #F4F0EB;
    }

    /* Transparent non-blocking top header — zero clipping */
    #MainMenu, footer, div[data-testid="stToolbar"], div[data-testid="stDecoration"] {
        display: none !important;
        visibility: hidden !important;
    }
    header[data-testid="stHeader"] {
        background: transparent !important;
        backdrop-filter: none !important;
        height: 2.2rem !important;
        pointer-events: none !important;
    }
    header[data-testid="stHeader"] button,
    div[data-testid="stSidebarCollapsedControl"] {
        pointer-events: auto !important;
        color: #1A1D46 !important;
    }

    /* Generous breathable page padding */
    .block-container {
        padding-top: 2.4rem !important;
        padding-bottom: 3.5rem !important;
        padding-left: 2.6rem !important;
        padding-right: 2.6rem !important;
        max-width: 1380px;
    }

    /* Calm Warm-Sand Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #ECE5DD;
        border-right: 1px solid #DFD5CA;
    }
    section[data-testid="stSidebar"] > div {
        padding-top: 1.8rem;
        padding-left: 1.25rem;
        padding-right: 1.25rem;
    }
    .sb-brand {
        padding-bottom: 16px;
        margin-bottom: 18px;
        border-bottom: 1px solid #DDD2C7;
    }
    .sb-eyebrow {
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: #A87373;
        margin-bottom: 4px;
    }
    .sb-title {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.22rem;
        font-weight: 800;
        color: #1A1D46;
        line-height: 1.2;
    }
    .sb-lbl {
        font-size: 0.73rem;
        font-weight: 700;
        letter-spacing: 0.09em;
        text-transform: uppercase;
        color: #3B3B5E;
        margin: 18px 0 10px 0;
    }
    .sb-card {
        background: #FFFFFF;
        border: 1px solid #E5DDD5;
        border-radius: 14px;
        padding: 12px 16px;
        box-shadow: 0 2px 10px rgba(26, 29, 70, 0.03);
    }
    .sb-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 7px 0;
        border-bottom: 1px solid #F2ECE6;
        font-size: 0.84rem;
    }
    .sb-row:last-child { border-bottom: none; }
    .sb-k { color: #67657C; }
    .sb-v {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.80rem;
        font-weight: 600;
        color: #1A1D46;
    }
    .roster-item {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 6.5px 0;
        border-bottom: 1px solid #F2ECE6;
        font-size: 0.82rem;
        color: #3B3B5E;
    }
    .roster-item:last-child { border-bottom: none; }
    .roster-tag {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.70rem;
        font-weight: 600;
        background: #F7ECEC;
        color: #1A1D46;
        border: 1px solid #D5B0B0;
        padding: 2px 7px;
        border-radius: 6px;
        min-width: 30px;
        text-align: center;
    }

    /* Editorial Hero Banner — Deep Navy with Soft Rose Accent */
    .hero-banner {
        background: linear-gradient(135deg, #1A1D46 0%, #272952 60%, #3B3B5E 100%);
        border-radius: 18px;
        padding: 30px 34px;
        margin-bottom: 24px;
        color: #F4F0EB;
        position: relative;
        overflow: hidden;
        box-shadow: 0 10px 28px rgba(26, 29, 70, 0.12);
    }
    .hero-banner::after {
        content: "";
        position: absolute;
        top: 0; left: 0; bottom: 0;
        width: 6px;
        background: #D5B0B0;
    }
    .hero-kicker {
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: #D5B0B0;
        margin-bottom: 8px;
    }
    .hero-title {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.85rem;
        font-weight: 800;
        color: #FFFFFF;
        letter-spacing: -0.02em;
        margin: 0 0 10px 0;
        line-height: 1.2;
    }
    .hero-sub {
        color: rgba(244, 240, 235, 0.82);
        font-size: 0.96rem;
        line-height: 1.6;
        margin: 0 0 18px 0;
        max-width: 780px;
    }
    .hero-meta {
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
    }
    .meta-chip {
        background: rgba(244, 240, 235, 0.10);
        border: 1px solid rgba(213, 176, 176, 0.35);
        color: #F4F0EB;
        padding: 5px 13px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 500;
    }

    /* Clean Spacious Navigation Tabs */
    div[data-baseweb="tab-list"] {
        background: #EAE3DA !important;
        border: 1px solid #DFD6CC !important;
        border-radius: 14px !important;
        padding: 6px !important;
        gap: 6px !important;
        margin-bottom: 24px !important;
    }
    button[data-baseweb="tab"] {
        background: transparent !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 9px 15px !important;
        color: #3B3B5E !important;
        font-family: 'DM Sans', sans-serif !important;
        font-size: 0.86rem !important;
        font-weight: 600 !important;
        white-space: nowrap !important;
        transition: all 0.15s ease !important;
    }
    button[data-baseweb="tab"]:hover {
        background: rgba(255, 255, 255, 0.65) !important;
        color: #1A1D46 !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        background: #1A1D46 !important;
        color: #F4F0EB !important;
        box-shadow: 0 4px 12px rgba(26, 29, 70, 0.16) !important;
    }
    div[data-baseweb="tab-highlight"], div[data-baseweb="tab-border"] { display: none !important; }

    /* Breathable White KPI Cards — exact uniform height across all rows */
    .kpi-card {
        background: #FFFFFF;
        border: 1px solid #E5DDD5;
        border-radius: 16px;
        padding: 20px 22px;
        height: 142px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        position: relative;
        overflow: hidden;
        box-shadow: 0 4px 16px rgba(26, 29, 70, 0.04);
    }
    .kpi-bar {
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 4px;
    }
    .kpi-label {
        font-size: 0.78rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #3B3B5E;
        margin-top: 2px;
    }
    .kpi-value {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-variant-numeric: tabular-nums;
        font-size: clamp(1.35rem, 1.65vw, 1.72rem);
        font-weight: 800;
        color: #1A1D46;
        line-height: 1.2;
        white-space: nowrap;
        margin: 8px 0 6px 0;
    }
    .kpi-sub {
        font-size: 0.82rem;
        color: #67657C;
        line-height: 1.35;
    }

    /* Section Headings with Generous Whitespace */
    .sec-title {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.22rem;
        font-weight: 700;
        color: #1A1D46;
        margin: 32px 0 6px 0;
        letter-spacing: -0.01em;
    }
    .sec-desc {
        font-size: 0.90rem;
        color: #67657C;
        margin-bottom: 18px;
        line-height: 1.55;
    }

    /* Clean White Chart Cards — zero padding so Plotly SVG width fits 100% cleanly */
    div[data-testid="stPlotlyChart"] {
        background: #FFFFFF;
        border: 1px solid #E5DDD5;
        border-radius: 16px;
        padding: 0 !important;
        box-shadow: 0 4px 16px rgba(26, 29, 70, 0.04);
        margin-bottom: 12px;
        overflow: hidden;
    }

    /* Airy 2x2 Pipeline & Summary Cards */
    .stage-card {
        background: #FFFFFF;
        border: 1px solid #E5DDD5;
        border-radius: 16px;
        padding: 22px 24px;
        min-height: 148px;
        margin-bottom: 14px;
        box-shadow: 0 4px 16px rgba(26, 29, 70, 0.04);
    }
    .stage-badge {
        display: inline-block;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        font-weight: 600;
        padding: 4px 10px;
        border-radius: 8px;
        margin-bottom: 10px;
        white-space: nowrap;
    }
    .stage-card h4 {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.04rem;
        font-weight: 700;
        color: #1A1D46;
        margin: 0 0 8px 0;
    }
    .stage-card p {
        font-size: 0.88rem;
        color: #3B3B5E;
        line-height: 1.6;
        margin: 0;
    }

    /* Calm Editorial Insight Boxes */
    .note-box {
        background: #FFFFFF;
        border: 1px solid #E5DDD5;
        border-left: 4px solid #1A1D46;
        border-radius: 14px;
        padding: 20px 24px;
        margin: 16px 0;
        color: #3B3B5E;
        font-size: 0.90rem;
        line-height: 1.72;
        box-shadow: 0 4px 14px rgba(26, 29, 70, 0.03);
    }
    .note-rose {
        border-left-color: #D5B0B0;
        background: #FDFBFB;
    }
    .note-box b { color: #1A1D46; }
    .note-box code {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.80rem;
        background: #F4F0EB;
        color: #1A1D46;
        padding: 2px 6px;
        border-radius: 5px;
    }

    /* Weighted Tree Banner */
    .weighted-banner {
        background: #F7ECEC;
        border: 1px solid #D5B0B0;
        color: #1A1D46;
        border-radius: 12px;
        padding: 12px 18px;
        font-size: 0.88rem;
        margin: 12px 0 18px 0;
        line-height: 1.5;
    }

    /* Natural White Frames for Original PySpark Matplotlib Plots on Tab 5 */
    div[data-testid="stImage"] {
        background: #FFFFFF;
        border: 1px solid #E5DDD5;
        border-radius: 16px;
        padding: 16px;
        min-height: 340px;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 4px 16px rgba(26, 29, 70, 0.04);
    }
    div[data-testid="stImage"] img {
        max-height: 315px;
        width: 100%;
        object-fit: contain;
        border-radius: 8px;
    }

    /* Clean Expanders & DataFrames */
    div[data-testid="stExpander"] {
        background: #FFFFFF;
        border: 1px solid #E5DDD5;
        border-radius: 12px;
        margin-bottom: 10px;
    }
    div[data-testid="stDataFrame"] {
        background: #FFFFFF;
        border: 1px solid #E5DDD5;
        border-radius: 14px;
        overflow: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# =============================================================================
# Cohesive Palette & Helpers (#F4F0EB · #D5B0B0 · #3B3B5E · #1A1D46)
# =============================================================================
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
ASSETS_DIR = BASE_DIR / "assets"

PLOT_CFG = {"displayModeBar": False, "scrollZoom": False, "doubleClick": False}

MONTH_NAMES = {
    1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun",
    7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec",
}
DAY_NAMES = {1: "Mon", 2: "Tue", 3: "Wed", 4: "Thu", 5: "Fri", 6: "Sat", 7: "Sun"}

P = {
    "cream": "#F4F0EB",
    "sand": "#DFD6CC",
    "rose": "#D5B0B0",
    "rose_deep": "#B37A7A",
    "slate": "#3B3B5E",
    "navy": "#1A1D46",
    "muted": "#8E8B9E",
}

# Custom Editorial Colorscales strictly harmonized to the 4-color palette
SCALE_NAVY_ROSE = [[0.0, "#EAE3DA"], [0.40, "#D5B0B0"], [0.75, "#3B3B5E"], [1.0, "#1A1D46"]]
SCALE_ROSE_NAVY = [[0.0, "#1A1D46"], [0.45, "#3B3B5E"], [0.78, "#D5B0B0"], [1.0, "#B37A7A"]]
SCALE_SOFT_NAVY = [[0.0, "#E4DDD5"], [0.50, "#6E6E91"], [1.0, "#1A1D46"]]
SCALE_SOFT_ROSE = [[0.0, "#F4EAE8"], [0.50, "#D5B0B0"], [1.0, "#9E6363"]]
SCALE_CM = [[0.0, "#F4F0EB"], [0.35, "#D5B0B0"], [0.72, "#3B3B5E"], [1.0, "#1A1D46"]]


@st.cache_data
def load_data():
    return {
        "time_month": pd.read_csv(DATA_DIR / "time_month.csv"),
        "time_weekday": pd.read_csv(DATA_DIR / "time_weekday.csv"),
        "time_hour": pd.read_csv(DATA_DIR / "time_hour.csv"),
        "airline": pd.read_csv(DATA_DIR / "airline_summary.csv"),
        "airport": pd.read_csv(DATA_DIR / "airport_summary.csv"),
        "cancel": pd.read_csv(DATA_DIR / "cancellation_summary.csv"),
        "cause": pd.read_csv(DATA_DIR / "cause_minutes.csv"),
        "cls": pd.read_csv(DATA_DIR / "classification_metrics.csv"),
        "reg": pd.read_csv(DATA_DIR / "regression_metrics.csv"),
    }


def kpi_card(label: str, value: str, sub: str, accent: str = P["navy"]):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-bar" style="background: {accent};"></div>
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_fig(fig: go.Figure, height: int = 400, title: str | None = None, bottom_legend: bool = True):
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        dragmode=False,
        font=dict(family="DM Sans, sans-serif", color="#3B3B5E", size=12.5),
        height=height,
        margin=dict(l=28, r=32, t=58 if title else 28, b=66 if bottom_legend else 38),
        hoverlabel=dict(bgcolor="#1A1D46", bordercolor="#D5B0B0", font=dict(color="#F4F0EB", size=12)),
        legend=dict(
            title_text="",
            orientation="h",
            yanchor="top",
            y=-0.18,
            xanchor="center",
            x=0.5,
            font=dict(size=12, color="#3B3B5E"),
        ),
    )
    if title:
        fig.update_layout(
            title=dict(
                text=title,
                font=dict(family="Plus Jakarta Sans, sans-serif", size=15, color="#1A1D46"),
                x=0.02,
                y=0.95,
            )
        )
    fig.update_xaxes(
        fixedrange=True,
        gridcolor="#EFEAE4",
        zerolinecolor="#DFD6CC",
        tickfont=dict(color="#3B3B5E", size=11.5),
        title_font=dict(color="#3B3B5E", size=12),
        automargin=True,
    )
    fig.update_yaxes(
        fixedrange=True,
        gridcolor="#EFEAE4",
        zerolinecolor="#DFD6CC",
        tickfont=dict(color="#3B3B5E", size=11.5),
        title_font=dict(color="#3B3B5E", size=12),
        automargin=True,
    )
    return fig


data = load_data()

total_sched = int(data["time_month"]["flights"].sum())
total_elig = int(data["time_month"]["eligible"].sum())
total_late = int(data["time_month"]["late"].sum())
total_canc = int(data["time_month"]["cancelled"].sum())
total_diverted = total_sched - total_elig - total_canc
oct_unmatched = int(data["time_month"].loc[data["time_month"]["MONTH"] == 10, "flights"].iloc[0])

# =============================================================================
# Calm Sidebar
# =============================================================================
with st.sidebar:
    st.markdown(
        """
        <div class="sb-brand">
            <div class="sb-eyebrow">Apache Spark · Big Data</div>
            <div class="sb-title">Airline Delays 2015</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sb-lbl">Dataset Summary</div>', unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="sb-card">
            <div class="sb-row"><span class="sb-k">Raw Size</span><span class="sb-v">592.4 MB</span></div>
            <div class="sb-row"><span class="sb-k">Scheduled</span><span class="sb-v">{total_sched:,}</span></div>
            <div class="sb-row"><span class="sb-k">ML Eligible</span><span class="sb-v">{total_elig:,}</span></div>
            <div class="sb-row"><span class="sb-k">Train (Jan–Sep)</span><span class="sb-v">4,299,046</span></div>
            <div class="sb-row"><span class="sb-k">Test (Oct–Dec)</span><span class="sb-v">1,414,962</span></div>
            <div class="sb-row"><span class="sb-k">Features</span><span class="sb-v">670 dims</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sb-lbl">7-Member Team</div>', unsafe_allow_html=True)
    roster = [
        ("M1", "Data Foundation"),
        ("M2", "RDD Time Patterns"),
        ("M3", "Advanced RDD & SQL"),
        ("M4", "ML Base & Logistic"),
        ("M5", "Classification Tree"),
        ("M6", "Pipeline & Linear"),
        ("M7", "Regression Tree"),
    ]
    st.markdown(
        '<div class="sb-card">'
        + "".join(
            f'<div class="roster-item"><span class="roster-tag">{m}</span><span>{r}</span></div>'
            for m, r in roster
        )
        + "</div>",
        unsafe_allow_html=True,
    )

# =============================================================================
# Clean Editorial Hero Banner
# =============================================================================
st.markdown(
    """
    <div class="hero-banner">
        <div class="hero-kicker">U.S. DOT / BTS 2015 · Distributed Analytics &amp; Machine Learning</div>
        <div class="hero-title">2015 U.S. Flight Delays &amp; Cancellations</div>
        <div class="hero-sub">
            An end-to-end PySpark study of 5.82 million flights — combining RDD &amp; SQL analytics,
            leakage-free chronological modeling, and a full audit of the October airport-code shift.
        </div>
        <div class="hero-meta">
            <span class="meta-chip">PySpark 4.0 · 9 Aggregated CSVs</span>
            <span class="meta-chip">M2 ↔ M3: 12/12 Exact Match</span>
            <span class="meta-chip">October Shift Audited (486,165 rows)</span>
            <span class="meta-chip">4 ML Models · Zero Leakage</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# =============================================================================
# 6 Spacious Navigation Tabs
# =============================================================================
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Overview",
    "Time Patterns",
    "Airlines & Airports",
    "Classification",
    "Regression",
    "Summary & Viva",
])

# =============================================================================
# TAB 1: OVERVIEW (M1)
# =============================================================================
with tab1:
    k1, k2, k3, k4 = st.columns(4, gap="medium")
    with k1:
        kpi_card("Scheduled Flights", f"{total_sched:,}", "592.4 MB · 0 duplicates", P["navy"])
    with k2:
        kpi_card("Eligible Arrivals", f"{total_elig:,}", f"{total_elig / total_sched:.2%} of scheduled", P["slate"])
    with k3:
        kpi_card("Delayed (>= 15m)", f"{total_late:,}", f"{total_late / total_elig:.2%} of eligible", P["rose_deep"])
    with k4:
        kpi_card("Cancelled Flights", f"{total_canc:,}", f"{total_canc / total_sched:.2%} · 54.3% Weather", P["rose"])

    st.markdown('<div class="sec-title">Distributed Pipeline Architecture</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-desc">Member 1 publishes clean Parquet once; analytics and ML teams consume the same verified contract downstream.</div>', unsafe_allow_html=True)

    # Airy 2x2 Grid — plenty of width so text never feels cramped!
    r1a, r1b = st.columns(2, gap="medium")
    with r1a:
        st.markdown(
            """<div class="stage-card">
            <span class="stage-badge" style="background:#EAE6F0;color:#1A1D46;">MEMBER 1 · FOUNDATION</span>
            <h4>Schema Enforcement &amp; Broadcast Joins</h4>
            <p>Ingested 5.82M raw flights with an explicit 31-column schema, 3 broadcast LEFT joins (airlines, origin, destination), validated HHMM clocks, and deterministic SHA-256 <code>FLIGHT_ID</code>.</p>
            </div>""",
            unsafe_allow_html=True,
        )
    with r1b:
        st.markdown(
            """<div class="stage-card">
            <span class="stage-badge" style="background:#F7ECEC;color:#1A1D46;">MEMBERS 2 &amp; 3 · ANALYTICS</span>
            <h4>RDD Aggregations &amp; Spark SQL</h4>
            <p>Built monthly, weekday, and hourly profiles with RDD <code>reduceByKey</code>, benchmarked against <code>groupByKey</code> (8.17× speedup), and ranked carriers &amp; airports via SQL Window functions.</p>
            </div>""",
            unsafe_allow_html=True,
        )

    r2a, r2b = st.columns(2, gap="medium")
    with r2a:
        st.markdown(
            """<div class="stage-card">
            <span class="stage-badge" style="background:#EFECE8;color:#3B3B5E;">MEMBERS 4 &amp; 6 · SHARED ML PREP</span>
            <h4>Chronological Split &amp; 670-Dim Pipeline</h4>
            <p>Filtered 5.71M eligible arrivals, constructed both targets, split strictly by time (Jan–Sep Train vs. Oct–Dec Test), and fitted a train-only Spark ML feature pipeline.</p>
            </div>""",
            unsafe_allow_html=True,
        )
    with r2b:
        st.markdown(
            """<div class="stage-card">
            <span class="stage-badge" style="background:#E6E7F2;color:#1A1D46;">MEMBERS 4–7 · MODELING</span>
            <h4>4 Models Evaluated on Identical Test IDs</h4>
            <p>Trained Logistic Regression, Decision Tree Classifier, Linear Regression, and Decision Tree Regressor — evaluating Overall, October, and Nov–Dec separately.</p>
            </div>""",
            unsafe_allow_html=True,
        )

    st.markdown('<div class="sec-title">Data Flow &amp; Chronological Split</div>', unsafe_allow_html=True)
    col_fun, col_split = st.columns([1.15, 1], gap="medium")

    with col_fun:
        fun_vals = [total_sched, total_sched - total_canc, total_elig, 4299046, 1414962, total_late]
        fun_txt = [f"{v / 1e6:.2f}M ({v / total_sched:.1%})" for v in fun_vals]
        fig_fun = go.Figure(
            go.Funnel(
                y=[
                    "Scheduled Flights",
                    "Operated Flights",
                    "Arrival-Eligible (ML)",
                    "Train (Jan–Sep)",
                    "Test (Oct–Dec)",
                    "Delayed >= 15 min",
                ],
                x=fun_vals,
                text=fun_txt,
                textinfo="text",
                textposition="auto",
                textfont=dict(family="JetBrains Mono, monospace", size=11.5),
                marker=dict(color=["#1A1D46", "#2A2C56", "#3B3B5E", "#656384", "#B37A7A", "#D5B0B0"]),
                connector=dict(line=dict(color="#E5DDD5", width=1.2)),
            )
        )
        style_fig(fig_fun, height=400, title="Flight Population Funnel", bottom_legend=False)
        st.plotly_chart(fig_fun, width="stretch", config=PLOT_CFG)

    with col_split:
        split_df = pd.DataFrame([
            {"Period": "Train (Jan–Sep)", "Flights": 4299046, "UNKNOWN": "0%", "Delay": "19.45%"},
            {"Period": "Test · Oct", "Flights": 482878, "UNKNOWN": "100%", "Delay": "12.44%"},
            {"Period": "Test · Nov–Dec", "Flights": 932084, "UNKNOWN": "0%", "Delay": "17.95%"},
        ])
        fig_sp = px.bar(
            split_df,
            x="Period",
            y="Flights",
            color="Period",
            text=split_df.apply(lambda r: f"{r['Flights']:,}<br>Late: {r['Delay']}<br>UNK: {r['UNKNOWN']}", axis=1),
            color_discrete_sequence=[P["navy"], P["rose_deep"], P["slate"]],
        )
        fig_sp.update_traces(textposition="outside", textfont=dict(family="JetBrains Mono, monospace", size=11, color="#1A1D46"))
        fig_sp.update_layout(showlegend=False, yaxis_range=[0, 5550000], xaxis_title="")
        style_fig(fig_sp, height=400, title="Chronological Split & October Shift", bottom_legend=False)
        st.plotly_chart(fig_sp, width="stretch", config=PLOT_CFG)

    c_dq1, c_dq2 = st.columns(2, gap="medium")
    with c_dq1:
        st.markdown(
            f"""
            <div class="note-box note-rose">
            <b>October Airport Code Shift ({oct_unmatched:,} Scheduled / 482,878 Eligible)</b><br><br>
            In October 2015, BTS recorded 5-digit numeric airport IDs instead of 3-letter IATA codes.<br>
            • <b>M1:</b> Preserved every row using <code>LEFT</code> joins and flagged <code>ORIGIN_MATCHED = False</code>.<br>
            • <b>M3:</b> Named airport rankings cover <b>11/12 months</b> (October explicitly excluded).<br>
            • <b>M4–M7:</b> Mapped unmatched codes to <code>"UNKNOWN"</code> and scored Oct vs. Nov–Dec separately.
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c_dq2:
        st.markdown(
            f"""
            <div class="note-box">
            <b>Data Hygiene &amp; Anti-Leakage Contract</b><br><br>
            • <b>Missing Targets ({total_canc + total_diverted:,}):</b> Never filled with <code>0</code> (0 = on-time, null = unknown).<br>
            • <b>Signed Delays:</b> Negative arrival delays preserved for analytics; regression clips at <code>max(0, delay)</code>.<br>
            • <b>Clock Parsing:</b> Local <code>HHMM</code> validated to hours <code>0–23</code> (<code>2400 → 0</code>).<br>
            • <b>Zero Leakage:</b> Strictly pre-departure features enter all ML pipelines.
            </div>
            """,
            unsafe_allow_html=True,
        )

# =============================================================================
# TAB 2: TIME PATTERNS (M2)
# =============================================================================
with tab2:
    tm = data["time_month"].copy()
    tm["Month"] = tm["MONTH"].map(MONTH_NAMES)
    tm["delay_rate_pct"] = tm["delay_rate"] * 100
    tm["cancel_rate_pct"] = tm["cancel_rate"] * 100

    tw = data["time_weekday"].copy()
    tw["Day"] = tw["DAY_OF_WEEK"].map(DAY_NAMES)
    tw["delay_rate_pct"] = tw["delay_rate"] * 100
    tw["cancel_rate_pct"] = tw["cancel_rate"] * 100

    th = data["time_hour"].copy()
    th["delay_rate_pct"] = th["delay_rate"] * 100
    th["cancel_rate_pct"] = th["cancel_rate"] * 100
    th5 = th[th["sched_dep_hour"] >= 5]

    worst_m = tm.loc[tm["delay_rate_pct"].idxmax()]
    best_m = tm.loc[tm["delay_rate_pct"].idxmin()]
    peak_h = th5.loc[th5["delay_rate_pct"].idxmax()]
    calm_h = th5.loc[th5["delay_rate_pct"].idxmin()]

    t1, t2, t3, t4 = st.columns(4, gap="medium")
    with t1:
        kpi_card("Worst Delay Month", f"{worst_m['Month']} ({worst_m['delay_rate_pct']:.1f}%)", f"Avg +{worst_m['avg_delay']:.2f}m · Feb cancel 4.8%", P["rose_deep"])
    with t2:
        kpi_card("Smoothest Month", f"{best_m['Month']} ({best_m['delay_rate_pct']:.1f}%)", f"Avg {best_m['avg_delay']:.2f}m (early arrivals)", P["navy"])
    with t3:
        kpi_card("Peak Delay Hour", f"{int(peak_h['sched_dep_hour']):02d}:00 ({peak_h['delay_rate_pct']:.1f}%)", f"{int(peak_h['eligible']):,} departures", P["slate"])
    with t4:
        kpi_card("Quietest Morning", f"{int(calm_h['sched_dep_hour']):02d}:00 ({calm_h['delay_rate_pct']:.1f}%)", "3.6× lower than 20:00 peak", P["rose"])

    st.markdown('<div class="sec-title">Monthly, Intraday &amp; Weekly Delay Trends</div>', unsafe_allow_html=True)
    ctrl_l, ctrl_r = st.columns([2, 1], gap="medium")
    metric_choice = ctrl_l.radio(
        "Active Temporal Metric:",
        ["Arrival Delay Rate (%)", "Average Signed Delay (min)", "Cancellation Rate (%)"],
        horizontal=True,
    )
    hide_night = ctrl_r.checkbox("Hide overnight hours (00:00–04:00)", value=True)

    m_col, m_short, m_label, m_color, m_fill = {
        "Arrival Delay Rate (%)": ("delay_rate_pct", "Delay Rate (%)", "Arrival Delay Rate (%)", P["navy"], "rgba(26, 29, 70, 0.10)"),
        "Average Signed Delay (min)": ("avg_delay", "Avg Delay (min)", "Average Signed Delay (min)", P["slate"], "rgba(59, 59, 94, 0.12)"),
        "Cancellation Rate (%)": ("cancel_rate_pct", "Cancel Rate (%)", "Cancellation Rate (%)", P["rose_deep"], "rgba(179, 122, 122, 0.16)"),
    }[metric_choice]

    fig_combo = make_subplots(specs=[[{"secondary_y": True}]])
    fig_combo.add_trace(
        go.Bar(
            x=tm["Month"],
            y=tm["flights"],
            name="Scheduled Flights",
            marker_color="rgba(213, 176, 176, 0.48)",
            marker_line_color="rgba(179, 122, 122, 0.45)",
            marker_line_width=1,
            hovertemplate="<b>%{x}</b><br>Scheduled: %{y:,}<extra></extra>",
        ),
        secondary_y=False,
    )
    fig_combo.add_trace(
        go.Scatter(
            x=tm["Month"],
            y=tm[m_col],
            name=m_short,
            mode="lines+markers+text",
            text=[f"{v:.1f}" for v in tm[m_col]],
            textposition="top center",
            textfont=dict(family="JetBrains Mono, monospace", size=11, color="#1A1D46"),
            line=dict(color=m_color, width=3),
            marker=dict(size=8, color=m_color, line=dict(width=2, color="#FFFFFF")),
            hovertemplate=f"<b>%{{x}}</b><br>{m_short}: %{{y:.2f}}<extra></extra>",
        ),
        secondary_y=True,
    )
    style_fig(fig_combo, height=400, title=f"Monthly Flight Volume vs. {m_short}", bottom_legend=True)
    fig_combo.update_yaxes(title_text="Scheduled Flights", secondary_y=False, showgrid=False)
    y_cfg = {
        "delay_rate_pct": ([0, 30], 5),
        "avg_delay": ([-2, 12], 2),
        "cancel_rate_pct": ([0, 6], 1),
    }[m_col]
    fig_combo.update_yaxes(title_text=m_label, secondary_y=True, range=y_cfg[0], dtick=y_cfg[1])
    st.plotly_chart(fig_combo, width="stretch", config=PLOT_CFG)

    col_hr, col_wd = st.columns([1.4, 1], gap="medium")
    with col_hr:
        th_view = th[th["sched_dep_hour"] >= 5] if hide_night else th
        fig_hr = go.Figure()
        fig_hr.add_trace(
            go.Scatter(
                x=th_view["sched_dep_hour"],
                y=th_view[m_col],
                mode="lines+markers",
                fill="tozeroy",
                line=dict(color=m_color, width=3, shape="spline"),
                fillcolor=m_fill,
                marker=dict(size=7, color=m_color, line=dict(width=1.5, color="#FFFFFF")),
                customdata=th_view[["eligible", "late", "cancelled"]],
                hovertemplate="<b>Hour %{x:02d}:00</b><br>"
                              f"{m_short}: %{{y:.2f}}<br>"
                              "Eligible: %{customdata[0]:,}<br>Late: %{customdata[1]:,}<extra></extra>",
            )
        )
        style_fig(fig_hr, height=370, title=f"Intraday Delay Propagation — {m_short}", bottom_legend=False)
        fig_hr.update_xaxes(title_text="Scheduled Departure Hour (Local)", dtick=1)
        fig_hr.update_yaxes(title_text=m_label)
        st.plotly_chart(fig_hr, width="stretch", config=PLOT_CFG)

    with col_wd:
        fig_wd = px.bar(
            tw,
            x="Day",
            y=m_col,
            text=tw[m_col].map(lambda v: f"{v:.1f}"),
            color=m_col,
            color_continuous_scale=SCALE_NAVY_ROSE,
            hover_data={"flights": ":,", "eligible": ":,", "late": ":,"},
        )
        fig_wd.update_traces(textposition="outside", textfont=dict(family="JetBrains Mono, monospace", size=11, color="#1A1D46"))
        fig_wd.update_layout(
            coloraxis_showscale=False,
            xaxis_title="",
            yaxis_title=m_label,
            yaxis_range=[min(0, float(tw[m_col].min()) * 1.2), float(tw[m_col].max()) * 1.20],
        )
        style_fig(fig_wd, height=370, title=f"Day of Week — {m_short}", bottom_legend=False)
        st.plotly_chart(fig_wd, width="stretch", config=PLOT_CFG)

    with st.expander("View Monthly RDD Summary Table (time_month.csv)"):
        st.dataframe(
            tm[["MONTH", "Month", "flights", "eligible", "late", "cancelled", "delay_rate", "cancel_rate", "avg_delay"]],
            width="stretch",
            hide_index=True,
        )

# =============================================================================
# TAB 3: AIRLINES & AIRPORTS (M3)
# =============================================================================
with tab3:
    al = data["airline"].copy()
    al["delay_rate_pct"] = al["delay_rate"] * 100
    al["cancel_rate_pct"] = al["cancel_rate"] * 100
    al["label"] = al["AIRLINE_NAME"] + " (" + al["AIRLINE"] + ")"

    ap = data["airport"].copy()
    ap["delay_rate_pct"] = ap["delay_rate"] * 100
    ap["cancel_rate_pct"] = ap["cancel_rate"] * 100
    ap["airport_label"] = ap["ORIGIN_AIRPORT"] + " — " + ap["ORIGIN_CITY"] + ", " + ap["ORIGIN_STATE"]

    m1_k, m2_k, m3_k, m4_k = st.columns(4, gap="medium")
    with m1_k:
        kpi_card("RDD Speedup", "8.17× faster", "reduceByKey vs groupByKey", P["navy"])
    with m2_k:
        kpi_card("Cached Speedup", "6.57× faster", "MEMORY_AND_DISK cached", P["slate"])
    with m3_k:
        kpi_card("M2 ↔ M3 Check", "12 / 12 Exact", "Zero count discrepancy", P["rose_deep"])
    with m4_k:
        kpi_card("Qualified Airports", "224 / 322", ">= 1,000 eligible · 11/12 mos", P["rose"])

    st.markdown('<div class="sec-title">1. Airline Reliability Quadrant &amp; Ranking</div>', unsafe_allow_html=True)
    al_sort_by = st.radio(
        "Rank carriers by:",
        ["delay_rate_pct", "avg_delay", "cancel_rate_pct"],
        horizontal=True,
        format_func=lambda k: {
            "delay_rate_pct": "Arrival Delay Rate (%)",
            "avg_delay": "Average Signed Delay (min)",
            "cancel_rate_pct": "Cancellation Rate (%)",
        }[k],
    )

    c_al1, c_al2 = st.columns([1.08, 1], gap="medium")
    with c_al1:
        fig_quad = go.Figure(
            go.Scatter(
                x=al["eligible"],
                y=al["delay_rate_pct"],
                mode="markers",
                text=al["AIRLINE"],
                marker=dict(
                    size=(al["cancelled"] / al["cancelled"].max()) * 24 + 10,
                    color=al["avg_delay"],
                    colorscale=SCALE_ROSE_NAVY,
                    colorbar=dict(title="Avg Delay (m)", thickness=11, len=0.72, tickfont=dict(size=10.5)),
                    line=dict(width=1.4, color="#FFFFFF"),
                ),
                customdata=al[["AIRLINE_NAME", "delay_rate_pct", "cancel_rate_pct", "avg_delay", "cancelled"]],
                hovertemplate="<b>%{customdata[0]} (%{text})</b><br>"
                              "Eligible: %{x:,}<br>Delay Rate: %{customdata[1]:.2f}%<br>"
                              "Cancel Rate: %{customdata[2]:.2f}%<br>Avg Delay: %{customdata[3]:.2f} min<br>"
                              "Cancelled: %{customdata[4]:,}<extra></extra>",
            )
        )
        offsets = {
            "NK": (22, -10),
            "F9": (24, 0),
            "B6": (-26, -22),
            "MQ": (6, -30),
            "UA": (14, -32),
            "EV": (44, -14),
            "OO": (-22, 26),
            "AA": (26, 18),
            "VX": (-22, -18),
            "US": (0, 24),
            "WN": (0, -30),
            "DL": (0, -20),
            "AS": (24, 0),
            "HA": (22, 10),
        }
        for _, row in al.iterrows():
            ax, ay = offsets.get(row["AIRLINE"], (0, -18))
            fig_quad.add_annotation(
                x=row["eligible"],
                y=row["delay_rate_pct"],
                text=f"<b>{row['AIRLINE']}</b>",
                showarrow=True,
                arrowhead=0,
                arrowwidth=1,
                arrowcolor="rgba(59, 59, 94, 0.35)",
                ax=ax,
                ay=ay,
                font=dict(family="JetBrains Mono, monospace", size=10.5, color="#1A1D46"),
            )
        mean_y = float(al["delay_rate_pct"].mean())
        fig_quad.add_hline(y=mean_y, line_dash="dot", line_color="#B37A7A")
        fig_quad.add_annotation(
            x=950000,
            y=mean_y,
            text=f"Avg {mean_y:.1f}%",
            showarrow=False,
            yshift=-14,
            font=dict(family="JetBrains Mono, monospace", size=10, color="#A87373"),
        )
        style_fig(fig_quad, height=455, title="Volume vs. Delay Rate (Bubble = Cancellations)", bottom_legend=False)
        fig_quad.update_xaxes(title_text="Eligible Arrivals (Volume)", range=[-70000, 1420000])
        fig_quad.update_yaxes(title_text="Arrival Delay Rate (%)", range=[8, 33])
        st.plotly_chart(fig_quad, width="stretch", config=PLOT_CFG)

    with c_al2:
        al_s = al.sort_values(al_sort_by, ascending=True)
        suffix = "%" if "pct" in al_sort_by else "m"
        x_hi = float(al_s[al_sort_by].max()) * 1.38
        x_lo = min(0, float(al_s[al_sort_by].min()) * 1.3)
        fig_alb = px.bar(
            al_s,
            x=al_sort_by,
            y="label",
            orientation="h",
            text=al_s[al_sort_by].map(lambda v: f"{v:.1f}{suffix}"),
            color=al_sort_by,
            color_continuous_scale=SCALE_NAVY_ROSE,
            hover_data={"eligible": ":,", "late": ":,", "cancelled": ":,"},
        )
        fig_alb.update_traces(textposition="outside", cliponaxis=False, textfont=dict(family="JetBrains Mono, monospace", size=10.5, color="#1A1D46"))
        fig_alb.update_layout(coloraxis_showscale=False, yaxis_title="", xaxis_title="", xaxis_range=[x_lo, x_hi])
        style_fig(fig_alb, height=455, title="Ranked Carriers (SQL Window Ranking)", bottom_legend=False)
        fig_alb.update_layout(margin=dict(r=48))
        st.plotly_chart(fig_alb, width="stretch", config=PLOT_CFG)

    st.markdown('<div class="sec-title">2. Origin Airport Explorer (Matched IATA · 11/12 Months)</div>', unsafe_allow_html=True)
    af1, af2, af3, af4 = st.columns([1.15, 1.05, 0.85, 1.15], gap="medium")
    min_elig = af1.slider("Min eligible arrivals", 0, 20000, 1000, step=500)
    states = ["All States"] + sorted(ap["ORIGIN_STATE"].dropna().unique().tolist())
    sel_state = af2.selectbox("State", states)
    top_n = af3.slider("Top N", 5, 25, 15)
    ap_dir = af4.radio("Order", ["Worst Delay", "Best On-Time"], horizontal=True)

    ap_f = ap[ap["eligible"] >= min_elig].copy()
    if sel_state != "All States":
        ap_f = ap_f[ap_f["ORIGIN_STATE"] == sel_state]

    asc = ap_dir == "Best On-Time"
    ap_top = ap_f.sort_values("delay_rate_pct", ascending=asc).head(top_n)
    ap_plot = ap_top.sort_values("delay_rate_pct", ascending=not asc)

    fig_ap = px.bar(
        ap_plot,
        x="delay_rate_pct",
        y="airport_label",
        orientation="h",
        text=ap_plot.apply(lambda r: f"{r['delay_rate_pct']:.1f}% (n={int(r['eligible']):,})", axis=1),
        color="delay_rate_pct",
        color_continuous_scale=SCALE_SOFT_ROSE if not asc else SCALE_SOFT_NAVY,
        hover_data={"ORIGIN_NAME": True, "eligible": ":,", "avg_delay": ":.2f", "cancel_rate_pct": ":.2f"},
    )
    fig_ap.update_traces(textposition="outside", cliponaxis=False, textfont=dict(family="JetBrains Mono, monospace", size=10.5, color="#1A1D46"))
    fig_ap.update_layout(
        coloraxis_showscale=False,
        xaxis_title="Arrival Delay Rate (%)",
        yaxis_title="",
        xaxis_range=[0, max(38, float(ap_plot["delay_rate_pct"].max()) * 1.44)] if len(ap_plot) else [0, 38],
    )
    style_fig(
        fig_ap,
        height=460,
        title=f"Top {len(ap_plot)} Origin Airports ({ap_dir} · {len(ap_f)} matching)",
        bottom_legend=False,
    )
    fig_ap.update_layout(margin=dict(r=62))
    st.plotly_chart(fig_ap, width="stretch", config=PLOT_CFG)

    st.markdown('<div class="sec-title">3. Cancellations vs. Delay Causes</div>', unsafe_allow_html=True)
    cc1, cc2 = st.columns(2, gap="medium")
    with cc1:
        cn = data["cancel"].copy()
        cn_nz = cn[cn["cancelled_flights"] > 0]
        fig_cn = px.pie(
            cn_nz,
            names="cancellation_reason_name",
            values="cancelled_flights",
            hole=0.58,
            color_discrete_sequence=[P["navy"], P["slate"], P["rose"], P["rose_deep"]],
        )
        fig_cn.update_traces(
            textinfo="percent",
            textfont=dict(family="JetBrains Mono, monospace", size=12, color="#FFFFFF"),
            marker=dict(line=dict(color="#FFFFFF", width=2.5)),
        )
        fig_cn.add_annotation(
            text=f"<b>{total_canc:,}</b><br><span style='font-size:11px;color:#67657C'>Cancelled</span>",
            showarrow=False,
            font=dict(family="Plus Jakarta Sans, sans-serif", size=15, color="#1A1D46"),
        )
        style_fig(fig_cn, height=380, title="Cancellation Reasons (Unknown = 0)", bottom_legend=True)
        st.plotly_chart(fig_cn, width="stretch", config=PLOT_CFG)

    with cc2:
        cs = data["cause"].copy()
        cs["share_pct"] = cs["share_of_cause_minutes"] * 100
        cs["cause_clean"] = cs["cause_name"].str.replace("_DELAY", "", regex=False).str.replace("_", " ").str.title()
        cs_s = cs.sort_values("share_pct", ascending=True)
        fig_cs = px.bar(
            cs_s,
            x="share_pct",
            y="cause_clean",
            orientation="h",
            text=cs_s.apply(lambda r: f"{r['share_pct']:.1f}% ({r['total_cause_minutes'] / 1e6:.1f}M m)", axis=1),
            color="share_pct",
            color_continuous_scale=SCALE_SOFT_NAVY,
            hover_data={"total_cause_minutes": ":,", "positive_minute_flights": ":,"},
        )
        fig_cs.update_traces(textposition="outside", cliponaxis=False, textfont=dict(family="JetBrains Mono, monospace", size=10.5, color="#1A1D46"))
        fig_cs.update_layout(coloraxis_showscale=False, xaxis_title="Share of Delay Minutes (%)", yaxis_title="", xaxis_range=[0, 70])
        style_fig(fig_cs, height=380, title="Delay Cause Share (1.06M Late Flights)", bottom_legend=False)
        fig_cs.update_layout(margin=dict(r=54))
        st.plotly_chart(fig_cs, width="stretch", config=PLOT_CFG)

    st.markdown(
        """
        <div class="note-box note-rose">
        <b>Operational Contrast:</b> <b>Weather causes 54.3% of cancellations</b> (48,851 flights), yet accounts for only <b>4.95% of delay minutes</b>.
        Meanwhile, <b>Late Aircraft (39.8%)</b> and <b>Airline Operations (32.2%)</b> drive <b>72% of all delay minutes</b> — explaining why delays build up into the evening.
        </div>
        """,
        unsafe_allow_html=True,
    )

# =============================================================================
# TAB 4: CLASSIFICATION (M4 & M5)
# =============================================================================
with tab4:
    cls = data["cls"].copy()

    ctrl_c1, ctrl_c2, ctrl_c3 = st.columns([1.15, 1.15, 1.15], gap="medium")
    subgroup_cls = ctrl_c1.radio("Test Subgroup:", ["Overall", "October", "Nov-Dec"], horizontal=True, key="cls_sub")
    show_weighted = ctrl_c2.toggle("M5 Class-Weighted Tree (weightCol)", value=False)
    pick_m = ctrl_c3.selectbox(
        "Confusion Matrix Model:",
        ["Logistic Regression", "Decision Tree", "Baseline"],
        disabled=show_weighted,
    )

    sub_cls = cls[cls["subgroup"] == subgroup_cls].copy()
    n_sub = int(sub_cls["N"].iloc[0])
    pos_rate = float(sub_cls["positive_rate"].iloc[0])
    lr_auc = float(sub_cls.loc[sub_cls["model"] == "Logistic Regression", "roc_auc"].iloc[0])
    dt_auc = float(sub_cls.loc[sub_cls["model"] == "Decision Tree", "roc_auc"].iloc[0])

    c1, c2, c3, c4 = st.columns(4, gap="medium")
    with c1:
        kpi_card(f"Test Set ({subgroup_cls})", f"{n_sub:,}", "Held-out future months", P["navy"])
    with c2:
        kpi_card("Actual Late Rate", f"{pos_rate:.2%}", f"Majority acc = {1 - pos_rate:.2%}", P["rose_deep"])
    with c3:
        kpi_card("Logistic ROC-AUC", f"{lr_auc:.4f}", "Best ranking score", P["slate"])
    with c4:
        kpi_card("Tree ROC-AUC", f"{dt_auc:.4f}", f"{dt_auc - lr_auc:+.4f} vs. Logistic", P["rose"])

    if show_weighted:
        st.markdown(
            '<div class="weighted-banner"><b>M5 Class-Weighted Tree Active (Overall Test · weightCol = n0/n1):</b> '
            'Accuracy <b>75.94%</b> · Precision <b>22.24%</b> · Recall <b>19.91%</b> (up from 0%) · F1 <b>0.210</b> · True Positives: <b>45,271</b></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

    cl1, cl2 = st.columns([1.12, 1], gap="medium")
    with cl1:
        auc_df = cls[cls["model"] != "Baseline"].copy()
        fig_auc = px.bar(
            auc_df,
            x="subgroup",
            y="roc_auc",
            color="model",
            barmode="group",
            text_auto=".4f",
            category_orders={"subgroup": ["Overall", "October", "Nov-Dec"]},
            color_discrete_sequence=[P["navy"], P["rose_deep"]],
        )
        fig_auc.update_traces(textfont=dict(family="JetBrains Mono, monospace", size=11))
        fig_auc.add_hline(
            y=0.5,
            line_dash="dash",
            line_color="#A87373",
            annotation_text=" Random (0.50) ",
            annotation_position="bottom right",
            annotation_bgcolor="rgba(255, 255, 255, 0.92)",
            annotation_font=dict(family="JetBrains Mono, monospace", size=10.5, color="#A87373"),
        )
        fig_auc.update_layout(yaxis_range=[0.45, 0.66], yaxis_title="ROC-AUC Score", xaxis_title="")
        style_fig(fig_auc, height=400, title="ROC-AUC: Overall vs. October & Nov–Dec", bottom_legend=True)
        st.plotly_chart(fig_auc, width="stretch", config=PLOT_CFG)

    with cl2:
        if show_weighted:
            tn, fp, fn, tp = 1029243, 158297, 182151, 45271
            cm_title = "Confusion Matrix — Weighted Tree"
        else:
            rm = sub_cls[sub_cls["model"] == pick_m].iloc[0]
            tn, fp, fn, tp = int(rm["TN"]), int(rm["FP"]), int(rm["FN"]), int(rm["TP"])
            cm_title = f"Confusion Matrix — {pick_m} ({subgroup_cls})"

        z = [[tn, fp], [fn, tp]]
        fig_cm = go.Figure(
            data=go.Heatmap(
                z=z,
                x=["Pred 0 (On-Time)", "Pred 1 (Late)"],
                y=["Actual 0 (On-Time)", "Actual 1 (Late)"],
                text=[[f"{v:,}" for v in row] for row in z],
                texttemplate="<b>%{text}</b>",
                textfont=dict(family="JetBrains Mono, monospace", size=14),
                colorscale=SCALE_CM,
                showscale=False,
            )
        )
        style_fig(fig_cm, height=400, title=cm_title, bottom_legend=False)
        st.plotly_chart(fig_cm, width="stretch", config=PLOT_CFG)

    disp_cls = sub_cls[["model", "N", "TP", "TN", "FP", "FN", "accuracy", "precision", "recall", "F1", "roc_auc", "pr_auc"]].copy()
    disp_cls.columns = ["Model", "N", "TP", "TN", "FP", "FN", "Acc", "Prec", "Rec", "F1", "ROC-AUC", "PR-AUC"]
    for col_f in ["Acc", "Prec", "Rec", "F1", "ROC-AUC", "PR-AUC"]:
        disp_cls[col_f] = disp_cls[col_f].round(4)
    st.dataframe(disp_cls, width="stretch", hide_index=True)

    st.markdown('<div class="sec-title">Feature Importance &amp; Key Classification Findings</div>', unsafe_allow_html=True)
    fi_col, txt_col = st.columns([1.12, 1], gap="medium")
    with fi_col:
        fi_df = pd.DataFrame([
            {"Feature": "Scheduled Departure Hour", "Importance (%)": 95.7029},
            {"Feature": "Airline: Southwest (WN)", "Importance (%)": 2.4549},
            {"Feature": "Airline: Spirit (NK)", "Importance (%)": 1.5088},
            {"Feature": "Dest Airport: Chicago (ORD)", "Importance (%)": 0.2799},
            {"Feature": "Scheduled Duration (min)", "Importance (%)": 0.0535},
        ]).sort_values("Importance (%)", ascending=True)
        fig_fi = px.bar(
            fi_df,
            x="Importance (%)",
            y="Feature",
            orientation="h",
            text=fi_df["Importance (%)"].map(lambda v: f"{v:.2f}%"),
            color="Importance (%)",
            color_continuous_scale=SCALE_SOFT_NAVY,
        )
        fig_fi.update_traces(textposition="outside", cliponaxis=False, textfont=dict(family="JetBrains Mono, monospace", size=11, color="#1A1D46"))
        fig_fi.update_layout(coloraxis_showscale=False, yaxis_title="", xaxis_title="Split Importance (%)", xaxis_range=[0, 126])
        style_fig(fig_fi, height=365, title="Top Decision Tree Features (M5 Spark Split)", bottom_legend=False)
        fig_fi.update_layout(margin=dict(r=48))
        st.plotly_chart(fig_fi, width="stretch", config=PLOT_CFG)

    with txt_col:
        st.markdown(
            """
            <div class="note-box note-rose" style="min-height: 382px; margin-top: 0;">
            <b>Key Classification Takeaways (M4 &amp; M5)</b><br><br>
            <b>1. Accuracy Paradox (83.93% Acc, 0.00 F1):</b><br>
            With 80.5% on-time flights in Train at threshold <code>0.5</code>, both default models predict <code>0</code> for all flights — matching the Majority Baseline.<br><br>
            <b>2. Ranking Signal Exists:</b><br>
            <code>ROC-AUC</code> shows Logistic Regression (<code>0.599</code>) outperforms Decision Tree (<code>0.575</code>) and random chance (<code>0.500</code>).<br><br>
            <b>3. Departure Hour Dominates (95.7%):</b><br>
            Flip the <b>Weighted Tree toggle</b> above to see True Positives jump from <code>0 → 45,271</code>.
            </div>
            """,
            unsafe_allow_html=True,
        )

# =============================================================================
# TAB 5: REGRESSION (M6 & M7)
# =============================================================================
with tab5:
    reg = data["reg"].copy()
    sub_map = {"Overall": "overall", "October": "october", "Nov-Dec": "nov_dec"}
    sub_reg_lbl = st.radio("Test Subgroup:", list(sub_map.keys()), horizontal=True, key="reg_sub")
    sub_reg = reg[reg["subgroup"] == sub_map[sub_reg_lbl]].copy()

    lin_r = sub_reg[sub_reg["model"] == "linear"].iloc[0]
    tree_r = sub_reg[sub_reg["model"] == "tree"].iloc[0]
    base_r = sub_reg[sub_reg["model"] == "baseline"].iloc[0]

    r1, r2, r3, r4 = st.columns(4, gap="medium")
    with r1:
        kpi_card("Best MAE (Tree)", f"{tree_r['MAE']:.2f} min", f"{tree_r['MAE'] - base_r['MAE']:.2f}m vs. baseline", P["navy"])
    with r2:
        kpi_card("Best RMSE (Linear)", f"{lin_r['RMSE']:.2f} min", f"R² = {lin_r['R2']:.4f}", P["slate"])
    with r3:
        kpi_card("Train-Mean Baseline", f"{base_r['MAE']:.2f} MAE", "Constant 12.60 min from train", P["muted"])
    with r4:
        kpi_card("Clipped Linear Preds", f"{int(lin_r['clipped_count']):,}", "Raw < 0 clipped at 0 · Tree: 0", P["rose_deep"])

    st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)
    rg1, rg2 = st.columns(2, gap="medium")
    with rg1:
        fig_mae = px.bar(
            reg,
            x="subgroup",
            y="MAE",
            color="model",
            barmode="group",
            text_auto=".2f",
            category_orders={"subgroup": ["overall", "october", "nov_dec"]},
            color_discrete_sequence=[P["navy"], P["slate"], P["rose"]],
        )
        fig_mae.update_traces(textfont=dict(family="JetBrains Mono, monospace", size=11))
        fig_mae.update_layout(yaxis_title="MAE (minutes · lower is better)", xaxis_title="")
        style_fig(fig_mae, height=385, title="MAE Comparison by Subgroup", bottom_legend=True)
        st.plotly_chart(fig_mae, width="stretch", config=PLOT_CFG)

    with rg2:
        fig_rmse = px.bar(
            reg,
            x="subgroup",
            y="RMSE",
            color="model",
            barmode="group",
            text_auto=".2f",
            category_orders={"subgroup": ["overall", "october", "nov_dec"]},
            color_discrete_sequence=[P["navy"], P["slate"], P["rose"]],
        )
        fig_rmse.update_traces(textfont=dict(family="JetBrains Mono, monospace", size=11))
        fig_rmse.update_layout(yaxis_title="RMSE (minutes · lower is better)", xaxis_title="")
        style_fig(fig_rmse, height=385, title="RMSE Comparison by Subgroup", bottom_legend=True)
        st.plotly_chart(fig_rmse, width="stretch", config=PLOT_CFG)

    st.dataframe(sub_reg, width="stretch", hide_index=True)

    sc_img = ASSETS_DIR / "scatter_actual_vs_predicted.png"
    er_img = ASSETS_DIR / "error_distribution.png"
    if sc_img.exists() and er_img.exists():
        st.markdown('<div class="sec-title">Original PySpark Diagnostic Plots (Member 7)</div>', unsafe_allow_html=True)
        st.markdown('<div class="sec-desc">Deterministic sample scatter (left) and Spark-aggregated error distribution across all 1.41M test flights (right).</div>', unsafe_allow_html=True)
        v1, v2 = st.columns(2, gap="medium")
        with v1:
            st.image(str(sc_img), width="stretch")
        with v2:
            st.image(str(er_img), width="stretch")

    st.markdown(
        """
        <div class="note-box">
        <b>Key Regression Takeaways:</b><br><br>
        • <b>Why RMSE (~34.8m) &gt;&gt; MAE (~14.6m):</b> 66.8% of eligible test flights have <code>delay_minutes = 0</code>, while extreme delays reach <code>1,638</code> min — heavily penalizing squared errors.<br>
        • <b>Clipping Negative Predictions:</b> Linear Regression produced <code>15,408</code> negative raw predictions; clipping at <code>0</code> aligns predictions with the non-negative target.<br>
        • <b>October vs. Nov–Dec:</b> October shows lower error despite 100% <code>UNKNOWN</code> airports because October had milder real delays (12.44% late vs. 17.95% in Nov–Dec).
        </div>
        """,
        unsafe_allow_html=True,
    )

# =============================================================================
# TAB 6: SUMMARY & VIVA Q&A
# =============================================================================
with tab6:
    st.markdown('<div class="sec-title">3 Core Project Takeaways</div>', unsafe_allow_html=True)
    e1, e2, e3 = st.columns(3, gap="medium")
    with e1:
        st.markdown(
            """<div class="stage-card" style="min-height: 210px;">
            <span class="stage-badge" style="background:#EAE6F0;color:#1A1D46;">01 · SCALE &amp; INTEGRITY</span>
            <h4>Zero Silent Data Loss</h4>
            <p>Processed all <b>5,819,079</b> flights (592.4 MB) in PySpark without Pandas conversion. Three broadcast LEFT joins preserved all <b>486,165</b> October numeric-ID flights transparently.</p>
            </div>""",
            unsafe_allow_html=True,
        )
    with e2:
        st.markdown(
            """<div class="stage-card" style="min-height: 210px;">
            <span class="stage-badge" style="background:#F7ECEC;color:#1A1D46;">02 · ANALYTICS</span>
            <h4>Propagation Drives Delays</h4>
            <p>Delays surge <b>3.6×</b> from 05:00 AM (7.27%) to 20:00 PM (26.32%). Late Aircraft + Airline operations cause <b>72%</b> of delay minutes, while Weather drives <b>54.3%</b> of cancellations.</p>
            </div>""",
            unsafe_allow_html=True,
        )
    with e3:
        st.markdown(
            """<div class="stage-card" style="min-height: 210px;">
            <span class="stage-badge" style="background:#EFECE8;color:#3B3B5E;">03 · ML HONESTY</span>
            <h4>Limits of Pre-Departure ML</h4>
            <p>Under strict chronological testing with zero leakage, schedules alone yield modest ranking signal (ROC-AUC 0.599) and R² ≈ 0 — proving real-time weather/turnaround data is essential.</p>
            </div>""",
            unsafe_allow_html=True,
        )

    st.markdown('<div class="sec-title">Defense / Viva Quick Reference</div>', unsafe_allow_html=True)
    qas = [
        (
            "Why did Member 1 use 3 LEFT joins instead of INNER joins?",
            "Because October contains 486,165 flights with 5-digit BTS numeric airport IDs that do not exist in airports.csv. An INNER join would have silently deleted an entire month of real flights. LEFT joins keep all 5,819,079 rows and flag unmatched airports via ORIGIN_MATCHED / DEST_MATCHED.",
        ),
        (
            "Why is filling missing ARRIVAL_DELAY with 0 wrong?",
            "Zero means a flight arrived exactly on time. The 105,071 missing ARRIVAL_DELAY rows are cancelled or diverted flights — filling them with 0 would fabricate on-time arrivals and corrupt both descriptive metrics and ML labels.",
        ),
        (
            "Why did reduceByKey outperform groupByKey by 8.17× uncached / 6.57× cached?",
            "Both are Wide transformations requiring a Shuffle, but reduceByKey performs map-side local combining inside each partition first (sending at most 14 airline tuples per partition), whereas groupByKey shuffles all 5.71M raw (airline, (delay, 1)) pairs across partitions.",
        ),
        (
            "Why did we use handleInvalid='keep' in StringIndexer instead of 'skip'?",
            "In October (inside the chronological Test set), all 482,878 eligible flights have ORIGIN_CAT='UNKNOWN' and DEST_CAT='UNKNOWN', which never appeared in Jan–Sep training. Using 'skip' would have dropped all of October from evaluation; 'keep' routes unseen categories safely into an extra bucket.",
        ),
        (
            "Why did Logistic Regression & Decision Tree get 83.93% Accuracy with 0.00 F1 at threshold 0.5?",
            "Because 80.55% of training flights are on-time and pre-departure schedule features alone rarely yield P(late) >= 0.5 under starter regularization. This demonstrates the Accuracy Paradox. Logistic Regression still achieved 0.599 ROC-AUC, and M5's class-weighted Decision Tree raised True Positives from 0 to 45,271 (19.9% Recall).",
        ),
        (
            "Why is R² near zero / slightly negative in Regression (and why did we clip at 0)?",
            "Exact arrival delay duration depends heavily on live weather, ATC holds, and inbound aircraft delays unknown before departure — so even in the lab's Spark ML example, linear R² can be slightly negative. Clipping Linear Regression's 15,408 negative predictions at 0 aligns them with the non-negative delay_minutes target.",
        ),
    ]
    for q, a in qas:
        with st.expander(q):
            st.write(a)
