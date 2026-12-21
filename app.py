from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

# =============================================================================
# Page Config (Emoji-Free Minimalist SaaS)
# =============================================================================
st.set_page_config(
    page_title="Airline Delays 2015 | Apache Spark Analytics",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =============================================================================
# Minimalist Editorial SaaS CSS — #F4F0EB · #ECE5DD · #FFFFFF · #1A1D46 · #3B3B5E · #D5B0B0
# =============================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&family=JetBrains+Mono:wght@500;600&display=swap');

    :root {
        --bg-cream: #F4F0EB;
        --bg-sand: #ECE5DD;
        --bg-card: #FFFFFF;
        --border-hairline: #E5DDD5;
        --border-sidebar: #DFD5CA;
        --navy: #1A1D46;
        --slate: #3B3B5E;
        --rose: #D5B0B0;
        --rose-deep: #A87373;
        --rose-tint: #F7ECEC;
        --muted: #67657C;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        color: var(--navy);
    }

    .stApp {
        background-color: var(--bg-cream);
    }

    /* Unified inline code styling everywhere (overrides Streamlit green default) */
    .stApp code {
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.80rem !important;
        background-color: #F4F0EB !important;
        color: #1A1D46 !important;
        border: 1px solid #E5DDD5;
        padding: 1.5px 5.5px !important;
        border-radius: 5px !important;
    }

    /* Hide only right-side Deploy/ToolbarActions + Streamlit heading anchor links */
    #MainMenu, footer, div[data-testid="stDecoration"],
    div[data-testid="stToolbarActions"], div[data-testid="stAppDeployButton"],
    div[data-testid="stHeaderActionElements"], a[data-testid="stHeaderActionElements"],
    .stMarkdown h1 a, .stMarkdown h2 a, .stMarkdown h3 a, .stMarkdown h4 a {
        display: none !important;
        visibility: hidden !important;
    }
    header[data-testid="stHeader"] {
        background: transparent !important;
        backdrop-filter: none !important;
        height: 3rem !important;
        pointer-events: none !important;
    }
    header[data-testid="stHeader"] button,
    div[data-testid="stExpandSidebarButton"],
    div[data-testid="stSidebarCollapsedControl"] {
        pointer-events: auto !important;
        color: var(--navy) !important;
        visibility: visible !important;
    }
    div[data-testid="stExpandSidebarButton"] button,
    div[data-testid="stSidebarCollapsedControl"] button {
        background: #FFFFFF !important;
        border: 1px solid #DFD5CA !important;
        border-radius: 8px !important;
        color: #1A1D46 !important;
        box-shadow: 0 1px 4px rgba(26, 29, 70, 0.08) !important;
    }

    /* Generous canvas padding + extra bottom clearance for Streamlit Cloud badge */
    .block-container {
        padding-top: 2.1rem !important;
        padding-bottom: 5.5rem !important;
        padding-left: 2.5rem !important;
        padding-right: 2.5rem !important;
        max-width: 1360px;
    }

    /* =========================================================================
       Sidebar — Calm Navigation-First SaaS Shell
       ========================================================================= */
    section[data-testid="stSidebar"] {
        background-color: var(--bg-sand);
        border-right: 1px solid var(--border-sidebar);
    }
    section[data-testid="stSidebar"] > div {
        padding-top: 1.5rem;
        padding-left: 1.05rem;
        padding-right: 1.05rem;
    }
    .sb-brand {
        padding: 0 4px 14px 4px;
        margin-bottom: 14px;
        border-bottom: 1px solid #DDD2C7;
    }
    .sb-eyebrow {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.68rem;
        font-weight: 600;
        letter-spacing: 0.11em;
        text-transform: uppercase;
        color: var(--rose-deep);
        margin-bottom: 3px;
    }
    .sb-title {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.15rem;
        font-weight: 800;
        color: var(--navy);
        letter-spacing: -0.02em;
        line-height: 1.2;
    }
    .sb-group-lbl {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.66rem;
        font-weight: 600;
        letter-spacing: 0.11em;
        text-transform: uppercase;
        color: var(--muted);
        margin: 14px 0 6px 6px;
    }

    /* Restrained SaaS Sidebar Nav Pills via st.button */
    section[data-testid="stSidebar"] div[data-testid="stButton"] {
        margin-bottom: 3px;
    }
    section[data-testid="stSidebar"] button[kind="secondary"] {
        background-color: transparent !important;
        border: 1px solid transparent !important;
        color: var(--slate) !important;
        border-radius: 10px !important;
        padding: 0.48rem 0.85rem !important;
        font-family: 'DM Sans', sans-serif !important;
        font-size: 0.88rem !important;
        font-weight: 500 !important;
        justify-content: flex-start !important;
        text-align: left !important;
        box-shadow: none !important;
        transition: background-color 0.14s ease, color 0.14s ease !important;
    }
    section[data-testid="stSidebar"] button[kind="secondary"]:hover {
        background-color: rgba(255, 255, 255, 0.58) !important;
        color: var(--navy) !important;
        border-color: transparent !important;
    }
    section[data-testid="stSidebar"] button[kind="primary"] {
        background-color: var(--navy) !important;
        border: 1px solid var(--navy) !important;
        color: #F4F0EB !important;
        border-radius: 10px !important;
        padding: 0.48rem 0.85rem !important;
        font-family: 'DM Sans', sans-serif !important;
        font-size: 0.88rem !important;
        font-weight: 600 !important;
        justify-content: flex-start !important;
        text-align: left !important;
        box-shadow: none !important;
    }
    section[data-testid="stSidebar"] button[kind="primary"]:hover {
        background-color: #252857 !important;
        border-color: #252857 !important;
    }

    .sb-divider {
        height: 1px;
        background: #DDD2C7;
        margin: 16px 0 12px 0;
    }
    .sb-scope-card {
        background: var(--bg-card);
        border: 1px solid var(--border-hairline);
        border-radius: 12px;
        padding: 10px 13px;
        margin-bottom: 10px;
    }
    .sb-scope-row {
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        gap: 8px;
        padding: 4.5px 0;
        border-bottom: 1px solid #F4F0EB;
        font-size: 0.78rem;
    }
    .sb-scope-row:last-child { border-bottom: none; }
    .sb-scope-k { color: var(--muted); }
    .sb-scope-v {
        font-family: 'JetBrains Mono', monospace;
        font-variant-numeric: tabular-nums;
        font-size: 0.75rem;
        font-weight: 600;
        color: var(--navy);
        text-align: right;
    }
    .roster-item {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 5px 0;
        border-bottom: 1px solid #F4F0EB;
        font-size: 0.78rem;
        color: var(--slate);
    }
    .roster-item:last-child { border-bottom: none; }
    .roster-tag {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.67rem;
        font-weight: 600;
        background: var(--rose-tint);
        color: var(--navy);
        border: 1px solid var(--rose);
        padding: 1px 6px;
        border-radius: 5px;
        min-width: 28px;
        text-align: center;
        flex-shrink: 0;
    }

    /* =========================================================================
       Calm Per-Page Header (Replaces Heavy Hero Banner)
       ========================================================================= */
    .page-hdr {
        padding-bottom: 16px;
        margin-bottom: 22px;
        border-bottom: 1px solid var(--border-hairline);
        display: flex;
        justify-content: space-between;
        align-items: flex-end;
        flex-wrap: wrap;
        gap: 12px;
    }
    .page-kicker {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.70rem;
        font-weight: 600;
        letter-spacing: 0.11em;
        text-transform: uppercase;
        color: var(--rose-deep);
        margin-bottom: 5px;
    }
    .page-title {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: clamp(1.45rem, 2.1vw, 1.82rem);
        font-weight: 800;
        color: var(--navy);
        letter-spacing: -0.025em;
        margin: 0 0 4px 0;
        line-height: 1.18;
    }
    .page-sub {
        font-size: 0.91rem;
        color: var(--muted);
        margin: 0;
        line-height: 1.5;
    }
    .page-badge {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        font-weight: 500;
        color: var(--slate);
        background: var(--bg-card);
        border: 1px solid var(--border-hairline);
        padding: 5px 11px;
        border-radius: 999px;
        white-space: nowrap;
    }

    /* =========================================================================
       Flat Minimalist Cards — Zero Clipping, Responsive Heights
       ========================================================================= */
    .kpi-card {
        background: var(--bg-card);
        border: 1px solid var(--border-hairline);
        border-radius: 13px;
        padding: 18px 20px;
        min-height: 118px;
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        box-shadow: 0 1px 2px rgba(26, 29, 70, 0.03);
    }
    .kpi-label {
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: var(--muted);
        line-height: 1.3;
    }
    .kpi-value {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-variant-numeric: tabular-nums;
        font-size: clamp(1.24rem, 1.6vw, 1.64rem);
        font-weight: 800;
        color: var(--navy);
        line-height: 1.2;
        margin: 8px 0 6px 0;
        word-break: break-word;
    }
    .kpi-sub {
        font-size: 0.80rem;
        color: var(--muted);
        line-height: 1.4;
    }
    .kpi-dot {
        display: inline-block;
        width: 7px;
        height: 7px;
        border-radius: 50%;
        margin-right: 6px;
        vertical-align: middle;
    }

    /* Section Headings */
    .sec-title {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.12rem;
        font-weight: 700;
        color: var(--navy);
        margin: 28px 0 4px 0;
        letter-spacing: -0.015em;
    }
    .sec-desc {
        font-size: 0.88rem;
        color: var(--muted);
        margin-bottom: 14px;
        line-height: 1.5;
    }

    /* Chart Cards — zero padding so Plotly SVG fits 100% cleanly */
    div[data-testid="stPlotlyChart"] {
        background: var(--bg-card);
        border: 1px solid var(--border-hairline);
        border-radius: 14px;
        padding: 0 !important;
        box-shadow: 0 1px 2px rgba(26, 29, 70, 0.03);
        margin-bottom: 12px;
        overflow: hidden;
    }

    /* Pipeline & Takeaway Stage Cards — flexible height, safe badge wrap */
    .stage-card {
        background: var(--bg-card);
        border: 1px solid var(--border-hairline);
        border-radius: 13px;
        padding: 20px 22px;
        min-height: 142px;
        height: 100%;
        margin-bottom: 12px;
        box-shadow: 0 1px 2px rgba(26, 29, 70, 0.03);
    }
    .stage-badge {
        display: inline-block;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.70rem;
        font-weight: 600;
        letter-spacing: 0.04em;
        padding: 3px 9px;
        border-radius: 6px;
        margin-bottom: 10px;
        background: #F4F0EB;
        color: var(--slate);
        border: 1px solid var(--border-hairline);
        white-space: normal;
        line-height: 1.35;
    }
    .stage-badge-rose {
        background: var(--rose-tint);
        color: var(--navy);
        border-color: var(--rose);
    }
    .stage-card h4 {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.0rem;
        font-weight: 700;
        color: var(--navy);
        margin: 0 0 7px 0;
        line-height: 1.3;
    }
    .stage-card p {
        font-size: 0.87rem;
        color: var(--slate);
        line-height: 1.62;
        margin: 0;
    }

    /* Editorial Note / Callout Boxes */
    .note-box {
        background: var(--bg-card);
        border: 1px solid var(--border-hairline);
        border-left: 3px solid var(--navy);
        border-radius: 12px;
        padding: 18px 20px;
        margin: 12px 0;
        color: var(--slate);
        font-size: 0.88rem;
        line-height: 1.68;
    }
    .note-rose {
        border-left-color: var(--rose-deep);
        background: #FCF9F9;
    }
    .note-box b { color: var(--navy); }

    /* Weighted Tree Status Strip */
    .weighted-banner {
        background: var(--rose-tint);
        border: 1px solid var(--rose);
        color: var(--navy);
        border-radius: 10px;
        padding: 10px 16px;
        font-size: 0.86rem;
        margin: 10px 0 16px 0;
        line-height: 1.5;
    }

    /* Clean White Frames for Original PySpark Diagnostic PNGs */
    div[data-testid="stImage"] {
        background: var(--bg-card);
        border: 1px solid var(--border-hairline);
        border-radius: 14px;
        padding: 14px;
        min-height: 325px;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 1px 2px rgba(26, 29, 70, 0.03);
    }
    div[data-testid="stImage"] img {
        max-height: 300px;
        width: 100%;
        object-fit: contain;
        border-radius: 6px;
    }
    .img-caption {
        font-size: 0.78rem;
        color: var(--muted);
        margin-top: 6px;
        margin-bottom: 12px;
        line-height: 1.45;
    }

    /* Clean Expanders & DataFrames */
    div[data-testid="stExpander"] {
        background: var(--bg-card);
        border: 1px solid var(--border-hairline);
        border-radius: 12px;
        margin-bottom: 8px;
    }
    section[data-testid="stSidebar"] div[data-testid="stExpander"] {
        background: var(--bg-card);
        border: 1px solid var(--border-hairline);
        border-radius: 12px;
    }
    div[data-testid="stDataFrame"] {
        background: var(--bg-card);
        border: 1px solid var(--border-hairline);
        border-radius: 12px;
        overflow: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# =============================================================================
# Constants, Palette & Helpers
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
    "sand": "#ECE5DD",
    "rose": "#D5B0B0",
    "rose_deep": "#A87373",
    "slate": "#3B3B5E",
    "navy": "#1A1D46",
    "muted": "#67657C",
}

SCALE_NAVY_ROSE = [[0.0, "#EAE3DA"], [0.40, "#D5B0B0"], [0.75, "#3B3B5E"], [1.0, "#1A1D46"]]
SCALE_ROSE_NAVY = [[0.0, "#1A1D46"], [0.45, "#3B3B5E"], [0.78, "#D5B0B0"], [1.0, "#A87373"]]
SCALE_SOFT_NAVY = [[0.0, "#E4DDD5"], [0.50, "#6E6E91"], [1.0, "#1A1D46"]]
SCALE_SOFT_ROSE = [[0.0, "#F4EAE8"], [0.50, "#D5B0B0"], [1.0, "#9E6363"]]
SCALE_CM = [[0.0, "#F4F0EB"], [0.35, "#D5B0B0"], [0.72, "#3B3B5E"], [1.0, "#1A1D46"]]


@st.cache_data
def load_data(cache_key: tuple[float, ...]) -> dict[str, pd.DataFrame]:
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


def _data_mtime_key() -> tuple[float, ...]:
    names = [
        "time_month.csv", "time_weekday.csv", "time_hour.csv",
        "airline_summary.csv", "airport_summary.csv", "cancellation_summary.csv",
        "cause_minutes.csv", "classification_metrics.csv", "regression_metrics.csv",
    ]
    return tuple((DATA_DIR / n).stat().st_mtime for n in names)


def fmt_compact(n: int) -> str:
    if n >= 1_000_000:
        return f"{n / 1_000_000:.2f}M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}K"
    return f"{n:,}"


def page_header(kicker: str, title: str, subtitle: str, badge: str | None = None):
    badge_html = f'<div class="page-badge">{badge}</div>' if badge else ""
    st.markdown(
        f"""
        <div class="page-hdr">
            <div>
                <div class="page-kicker">{kicker}</div>
                <div class="page-title">{title}</div>
                <div class="page-sub">{subtitle}</div>
            </div>
            {badge_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def kpi_card(label: str, value: str, sub: str, dot_color: str = P["navy"]):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label"><span class="kpi-dot" style="background:{dot_color};"></span>{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_fig(fig: go.Figure, height: int = 395, title: str | None = None, bottom_legend: bool = True):
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        dragmode=False,
        font=dict(family="DM Sans, sans-serif", color="#3B3B5E", size=12),
        height=height,
        margin=dict(l=24, r=28, t=54 if title else 24, b=62 if bottom_legend else 34),
        hoverlabel=dict(bgcolor="#1A1D46", bordercolor="#D5B0B0", font=dict(color="#F4F0EB", size=12)),
        legend=dict(
            title_text="",
            orientation="h",
            yanchor="top",
            y=-0.18,
            xanchor="center",
            x=0.5,
            font=dict(size=11.5, color="#3B3B5E"),
        ),
    )
    if title:
        fig.update_layout(
            title=dict(
                text=title,
                font=dict(family="Plus Jakarta Sans, sans-serif", size=14.5, color="#1A1D46"),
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


data = load_data(_data_mtime_key())

total_sched = int(data["time_month"]["flights"].sum())
total_elig = int(data["time_month"]["eligible"].sum())
total_late = int(data["time_month"]["late"].sum())
total_canc = int(data["time_month"]["cancelled"].sum())
total_diverted = total_sched - total_elig - total_canc
oct_unmatched = int(data["time_month"].loc[data["time_month"]["MONTH"] == 10, "flights"].iloc[0])

# =============================================================================
# Sidebar Navigation (Grouped SaaS Nav + Compact Scope & Collapsible Roster)
# =============================================================================
if "active_page" not in st.session_state:
    st.session_state.active_page = "Overview"

NAV_GROUPS = [
    ("ANALYTICS", ["Overview", "Time Patterns", "Airlines & Airports"]),
    ("MODELING & VIVA", ["Classification", "Regression", "Summary & Viva"]),
]

with st.sidebar:
    st.markdown(
        """
        <div class="sb-brand">
            <div class="sb-eyebrow">Apache Spark · BTS 2015</div>
            <div class="sb-title">Airline Delays</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    for group_label, items in NAV_GROUPS:
        st.markdown(f'<div class="sb-group-lbl">{group_label}</div>', unsafe_allow_html=True)
        for item in items:
            is_active = st.session_state.active_page == item
            if st.button(
                item,
                key=f"nav_{item}",
                type="primary" if is_active else "secondary",
                width="stretch",
            ):
                st.session_state.active_page = item
                st.rerun()

    st.markdown('<div class="sb-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="sb-group-lbl">Study Scope</div>', unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="sb-scope-card">
            <div class="sb-scope-row"><span class="sb-scope-k">Dataset</span><span class="sb-scope-v">592.4 MB · 2015</span></div>
            <div class="sb-scope-row"><span class="sb-scope-k">Scheduled</span><span class="sb-scope-v">{total_sched:,}</span></div>
            <div class="sb-scope-row"><span class="sb-scope-k">ML Base</span><span class="sb-scope-v">{total_elig:,}</span></div>
            <div class="sb-scope-row"><span class="sb-scope-k">Split</span><span class="sb-scope-v">Jan–Sep / Oct–Dec</span></div>
            <div class="sb-scope-row"><span class="sb-scope-k">Features</span><span class="sb-scope-v">670 dims · 4 models</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("Team Roster (M1–M7)", expanded=False):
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
            "".join(
                f'<div class="roster-item"><span class="roster-tag">{m}</span><span>{r}</span></div>'
                for m, r in roster
            ),
            unsafe_allow_html=True,
        )

active_page = st.session_state.active_page

# =============================================================================
# PAGE 1: OVERVIEW (M1)
# =============================================================================
if active_page == "Overview":
    page_header(
        "Analytics · Member 1 Foundation",
        "2015 U.S. Flight Delays & Cancellations",
        "End-to-end PySpark study across 5.82M flights, reconciled RDD/SQL tables, and chronological ML.",
        "PySpark 4.0 · 9 Spark CSVs · M2–M3 12/12 Match",
    )

    k1, k2, k3, k4 = st.columns(4, gap="medium")
    with k1:
        kpi_card("Scheduled Flights", f"{total_sched:,}", "592.4 MB CSV · 0 duplicates", P["navy"])
    with k2:
        kpi_card("Eligible Arrivals", f"{total_elig:,}", f"{total_elig / total_sched:.2%} of scheduled", P["slate"])
    with k3:
        kpi_card("Delayed (>= 15 min)", f"{total_late:,}", f"{total_late / total_elig:.2%} of eligible", P["rose_deep"])
    with k4:
        kpi_card("Cancelled Flights", f"{total_canc:,}", f"{total_canc / total_sched:.2%} · 54.3% Weather", P["rose"])

    st.markdown('<div class="sec-title">Data Flow & Chronological Split</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-desc">Population waterfall from raw BTS records to the leakage-free Jan–Sep Train / Oct–Dec Test split.</div>', unsafe_allow_html=True)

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
                constraintext="none",
                textfont=dict(family="JetBrains Mono, monospace", size=10.5),
                hovertemplate="<b>%{y}</b><br>Flights: %{x:,}<br>Share of Scheduled: %{percentInitial:.2%}<extra></extra>",
                marker=dict(color=["#1A1D46", "#2A2C56", "#3B3B5E", "#656384", "#A87373", "#D5B0B0"]),
                connector=dict(line=dict(color="#E5DDD5", width=1.2)),
            )
        )
        style_fig(fig_fun, height=390, title="Flight Population Funnel", bottom_legend=False)
        fig_fun.update_layout(margin=dict(l=20, r=78))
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
            text=split_df.apply(lambda r: f"{fmt_compact(r['Flights'])}<br>Late {r['Delay']}<br>UNK {r['UNKNOWN']}", axis=1),
            custom_data=["Delay", "UNKNOWN"],
            color_discrete_sequence=[P["navy"], P["rose_deep"], P["slate"]],
        )
        fig_sp.update_traces(
            textposition="outside",
            cliponaxis=False,
            textfont=dict(family="JetBrains Mono, monospace", size=10.5, color="#1A1D46"),
            hovertemplate="<b>%{x}</b><br>Eligible Flights: %{y:,}<br>Late Rate: %{customdata[0]}<br>UNKNOWN Airports: %{customdata[1]}<extra></extra>",
        )
        fig_sp.update_layout(showlegend=False, yaxis_range=[0, 5600000], xaxis_title="", yaxis_title="Eligible Flights")
        style_fig(fig_sp, height=390, title="Chronological Split & October Shift", bottom_legend=False)
        st.plotly_chart(fig_sp, width="stretch", config=PLOT_CFG)

    st.markdown('<div class="sec-title">Distributed Pipeline Architecture</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-desc">Single source of truth: Member 1 publishes enriched Parquet once; downstream analytics and ML consume it without re-cleaning.</div>', unsafe_allow_html=True)

    r1a, r1b = st.columns(2, gap="medium")
    with r1a:
        st.markdown(
            """<div class="stage-card">
            <span class="stage-badge">MEMBER 1 · FOUNDATION</span>
            <h4>Schema Enforcement & Broadcast Joins</h4>
            <p>Ingested 5.82M raw flights with an explicit 31-column schema, 3 broadcast <code>LEFT</code> joins (airlines, origin, destination), validated <code>HHMM</code> clocks, and deterministic SHA-256 <code>FLIGHT_ID</code>.</p>
            </div>""",
            unsafe_allow_html=True,
        )
    with r1b:
        st.markdown(
            """<div class="stage-card">
            <span class="stage-badge stage-badge-rose">MEMBERS 2 & 3 · ANALYTICS</span>
            <h4>RDD Aggregations & Spark SQL</h4>
            <p>Built monthly, weekday, and hourly profiles with RDD <code>reduceByKey</code>, benchmarked against <code>groupByKey</code> (4.78× faster uncached), and ranked carriers &amp; airports via SQL Window functions.</p>
            </div>""",
            unsafe_allow_html=True,
        )

    r2a, r2b = st.columns(2, gap="medium")
    with r2a:
        st.markdown(
            """<div class="stage-card">
            <span class="stage-badge">MEMBERS 4 & 6 · SHARED ML PREP</span>
            <h4>Chronological Split & 670-Dim Pipeline</h4>
            <p>Filtered 5.71M eligible arrivals, built both targets (<code>label_class</code>, <code>delay_minutes</code>), split strictly by time (Jan–Sep vs. Oct–Dec), and fitted a train-only Spark ML feature pipeline.</p>
            </div>""",
            unsafe_allow_html=True,
        )
    with r2b:
        st.markdown(
            """<div class="stage-card">
            <span class="stage-badge stage-badge-rose">MEMBERS 4–7 · MODELING</span>
            <h4>4 Models Evaluated on Identical Test IDs</h4>
            <p>Trained class-weighted Logistic Regression &amp; Decision Tree Classifiers alongside Linear &amp; Tree Regressors — evaluating Overall, October, and Nov–Dec subgroups separately.</p>
            </div>""",
            unsafe_allow_html=True,
        )

    c_dq1, c_dq2 = st.columns(2, gap="medium")
    with c_dq1:
        st.markdown(
            f"""
            <div class="note-box note-rose">
            <b>October Airport Code Shift ({oct_unmatched:,} Scheduled / 482,878 Eligible)</b><br><br>
            In October 2015, BTS recorded 5-digit numeric airport IDs instead of 3-letter IATA codes.<br>
            • <b>M1:</b> Preserved every row via <code>LEFT</code> joins and flagged <code>ORIGIN_MATCHED = False</code>.<br>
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
            <b>Data Hygiene & Anti-Leakage Contract</b><br><br>
            • <b>Missing Targets ({total_canc + total_diverted:,}):</b> Never filled with <code>0</code> (0 = on-time, null = unknown).<br>
            • <b>Signed Delays:</b> Negative arrival delays preserved for analytics; regression uses <code>max(0, delay)</code>.<br>
            • <b>Clock Parsing:</b> Local <code>HHMM</code> validated to hours <code>0–23</code> (<code>2400 → 0</code>).<br>
            • <b>Zero Leakage:</b> Strictly pre-departure features enter all ML pipelines.
            </div>
            """,
            unsafe_allow_html=True,
        )

# =============================================================================
# PAGE 2: TIME PATTERNS (M2)
# =============================================================================
elif active_page == "Time Patterns":
    page_header(
        "Analytics · Member 2 (PySpark RDD)",
        "Temporal Delay & Cancellation Patterns",
        "Monthly seasonality, intraday delay propagation, and day-of-week dynamics computed via RDD reduceByKey.",
        "12 Months · 24 Hours · 7 Weekdays",
    )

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

    st.markdown('<div class="sec-title">Monthly, Intraday & Weekly Trends</div>', unsafe_allow_html=True)
    ctrl_l, ctrl_r = st.columns([2.2, 1], gap="medium")
    metric_choice = ctrl_l.radio(
        "Active Metric:",
        ["Arrival Delay Rate (%)", "Average Signed Delay (min)", "Cancellation Rate (%)"],
        horizontal=True,
    )
    hide_night = ctrl_r.checkbox("Hide overnight hours (00:00–04:00)", value=True)

    m_col, m_short, m_unit, m_label, m_color, m_fill = {
        "Arrival Delay Rate (%)": ("delay_rate_pct", "Delay Rate", "%", "Arrival Delay Rate (%)", P["navy"], "rgba(26, 29, 70, 0.08)"),
        "Average Signed Delay (min)": ("avg_delay", "Avg Delay", " min", "Average Signed Delay (min)", P["slate"], "rgba(59, 59, 94, 0.10)"),
        "Cancellation Rate (%)": ("cancel_rate_pct", "Cancel Rate", "%", "Cancellation Rate (%)", P["rose_deep"], "rgba(168, 115, 115, 0.14)"),
    }[metric_choice]

    fig_combo = make_subplots(specs=[[{"secondary_y": True}]])
    fig_combo.add_trace(
        go.Bar(
            x=tm["Month"],
            y=tm["flights"],
            name="Scheduled Flights",
            marker_color="rgba(213, 176, 176, 0.48)",
            marker_line_color="rgba(168, 115, 115, 0.40)",
            marker_line_width=1,
            hovertemplate="<b>%{x} 2015</b><br>Scheduled Flights: %{y:,}<extra></extra>",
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
            textfont=dict(family="JetBrains Mono, monospace", size=10.5, color="#1A1D46"),
            line=dict(color=m_color, width=2.8),
            marker=dict(size=7.5, color=m_color, line=dict(width=2, color="#FFFFFF")),
            hovertemplate=f"<b>%{{x}} 2015</b><br>{m_short}: %{{y:.2f}}{m_unit}<extra></extra>",
        ),
        secondary_y=True,
    )
    style_fig(fig_combo, height=395, title=f"Monthly Volume vs. {m_label}", bottom_legend=True)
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
                line=dict(color=m_color, width=2.8, shape="spline"),
                fillcolor=m_fill,
                marker=dict(size=6.5, color=m_color, line=dict(width=1.5, color="#FFFFFF")),
                customdata=th_view[["eligible", "late", "cancelled"]],
                hovertemplate=(
                    "<b>Hour %{x:02d}:00</b><br>"
                    f"{m_short}: %{{y:.2f}}{m_unit}<br>"
                    "Eligible: %{customdata[0]:,}<br>"
                    "Delayed >=15m: %{customdata[1]:,}<br>"
                    "Cancelled: %{customdata[2]:,}<extra></extra>"
                ),
            )
        )
        style_fig(fig_hr, height=365, title=f"Intraday Propagation — {m_label}", bottom_legend=False)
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
            custom_data=["flights", "eligible", "late"],
        )
        fig_wd.update_traces(
            textposition="outside",
            cliponaxis=False,
            textfont=dict(family="JetBrains Mono, monospace", size=10.5, color="#1A1D46"),
            hovertemplate=(
                "<b>%{x}</b><br>"
                f"{m_short}: %{{y:.2f}}{m_unit}<br>"
                "Scheduled: %{customdata[0]:,}<br>"
                "Eligible: %{customdata[1]:,}<br>"
                "Delayed >=15m: %{customdata[2]:,}<extra></extra>"
            ),
        )
        fig_wd.update_layout(
            coloraxis_showscale=False,
            xaxis_title="",
            yaxis_title=m_label,
            yaxis_range=[min(0, float(tw[m_col].min()) * 1.2), float(tw[m_col].max()) * 1.22],
        )
        style_fig(fig_wd, height=365, title=f"Day of Week — {m_short}", bottom_legend=False)
        st.plotly_chart(fig_wd, width="stretch", config=PLOT_CFG)

    with st.expander("Monthly RDD Table (time_month.csv)"):
        tm_disp = tm[["MONTH", "Month", "flights", "eligible", "late", "cancelled", "delay_rate", "cancel_rate", "avg_delay"]].copy()
        st.dataframe(tm_disp, width="stretch", hide_index=True)
        st.download_button(
            "Download CSV",
            data=tm_disp.to_csv(index=False).encode("utf-8"),
            file_name="time_month_summary.csv",
            mime="text/csv",
        )

# =============================================================================
# PAGE 3: AIRLINES & AIRPORTS (M3)
# =============================================================================
elif active_page == "Airlines & Airports":
    page_header(
        "Analytics · Member 3 (Advanced RDD & Spark SQL)",
        "Carriers, Origin Airports & Delay Drivers",
        "SQL Window rankings, RDD shuffle benchmarks, IATA airport explorer (11/12 months), and root-cause shares.",
        "14 Carriers · 224 Qualified Airports · 4.78× Speedup",
    )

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
        kpi_card("RDD Speedup", "4.78× faster", "0.594s vs 2.842s (uncached)", P["navy"])
    with m2_k:
        kpi_card("Cached Speedup", "1.70× faster", "7.146s vs 12.135s (cached)", P["slate"])
    with m3_k:
        kpi_card("M2–M3 Cross-Check", "12 / 12 Exact", "Zero count discrepancy", P["rose_deep"])
    with m4_k:
        kpi_card("Qualified Airports", "224 / 322", ">= 1,000 eligible · 11/12 mos", P["rose"])

    st.markdown('<div class="sec-title">1. Airline Reliability Quadrant & Ranking</div>', unsafe_allow_html=True)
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

    c_al1, c_al2 = st.columns([1.06, 1], gap="medium")
    with c_al1:
        fig_quad = go.Figure(
            go.Scatter(
                x=al["eligible"],
                y=al["delay_rate_pct"],
                mode="markers",
                text=al["AIRLINE"],
                marker=dict(
                    size=(al["cancelled"] / al["cancelled"].max()) * 23 + 10,
                    color=al["avg_delay"],
                    colorscale=SCALE_ROSE_NAVY,
                    colorbar=dict(title="Avg Delay (m)", thickness=10, len=0.72, tickfont=dict(size=10)),
                    line=dict(width=1.4, color="#FFFFFF"),
                ),
                customdata=al[["AIRLINE_NAME", "delay_rate_pct", "cancel_rate_pct", "avg_delay", "cancelled"]],
                hovertemplate=(
                    "<b>%{customdata[0]} (%{text})</b><br>"
                    "Eligible Arrivals: %{x:,}<br>"
                    "Delay Rate: %{customdata[1]:.2f}%<br>"
                    "Cancel Rate: %{customdata[2]:.2f}%<br>"
                    "Avg Delay: %{customdata[3]:.2f} min<br>"
                    "Cancelled: %{customdata[4]:,}<extra></extra>"
                ),
            )
        )
        offsets = {
            "NK": (22, -10), "F9": (24, 0), "B6": (-26, -22), "MQ": (6, -30),
            "UA": (14, -32), "EV": (44, -14), "OO": (-22, 26), "AA": (26, 18),
            "VX": (-22, -18), "US": (0, 24), "WN": (0, -30), "DL": (0, -20),
            "AS": (24, 0), "HA": (22, 10),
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
                font=dict(family="JetBrains Mono, monospace", size=10, color="#1A1D46"),
            )
        mean_y = float(al["delay_rate_pct"].mean())
        fig_quad.add_hline(y=mean_y, line_dash="dot", line_color="#A87373")
        fig_quad.add_annotation(
            x=950000,
            y=mean_y,
            text=f"Avg {mean_y:.1f}%",
            showarrow=False,
            yshift=-14,
            font=dict(family="JetBrains Mono, monospace", size=10, color="#A87373"),
        )
        style_fig(fig_quad, height=455, title="Volume vs. Delay Rate (Size = Cancellations)", bottom_legend=False)
        fig_quad.update_xaxes(title_text="Eligible Arrivals", range=[-70000, 1440000])
        fig_quad.update_yaxes(title_text="Arrival Delay Rate (%)", range=[8, 33])
        st.plotly_chart(fig_quad, width="stretch", config=PLOT_CFG)

    with c_al2:
        al_s = al.sort_values(al_sort_by, ascending=True)
        suffix = "%" if "pct" in al_sort_by else "m"
        unit_full = "%" if "pct" in al_sort_by else " min"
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
            custom_data=["eligible", "late", "cancelled"],
        )
        fig_alb.update_traces(
            textposition="outside",
            cliponaxis=False,
            textfont=dict(family="JetBrains Mono, monospace", size=10, color="#1A1D46"),
            hovertemplate=(
                "<b>%{y}</b><br>"
                f"Metric: %{{x:.2f}}{unit_full}<br>"
                "Eligible: %{customdata[0]:,}<br>"
                "Delayed >=15m: %{customdata[1]:,}<br>"
                "Cancelled: %{customdata[2]:,}<extra></extra>"
            ),
        )
        fig_alb.update_layout(coloraxis_showscale=False, yaxis_title="", xaxis_title="", xaxis_range=[x_lo, x_hi])
        style_fig(fig_alb, height=455, title="Ranked Carriers (SQL Window Ranking)", bottom_legend=False)
        fig_alb.update_layout(margin=dict(l=20, r=48))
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

    if len(ap_plot) == 0:
        st.info("No airports match the current filter criteria. Lower the minimum eligible arrivals or select All States.")
    else:
        fig_ap = px.bar(
            ap_plot,
            x="delay_rate_pct",
            y="airport_label",
            orientation="h",
            text=ap_plot.apply(lambda r: f"{r['delay_rate_pct']:.1f}% (n={int(r['eligible']):,})", axis=1),
            color="delay_rate_pct",
            color_continuous_scale=SCALE_SOFT_ROSE if not asc else SCALE_SOFT_NAVY,
            custom_data=["ORIGIN_NAME", "eligible", "avg_delay", "cancel_rate_pct"],
        )
        fig_ap.update_traces(
            textposition="outside",
            cliponaxis=False,
            textfont=dict(family="JetBrains Mono, monospace", size=10, color="#1A1D46"),
            hovertemplate=(
                "<b>%{y}</b><br>%{customdata[0]}<br>"
                "Delay Rate: %{x:.2f}%<br>"
                "Eligible: %{customdata[1]:,}<br>"
                "Avg Delay: %{customdata[2]:.2f} min<br>"
                "Cancel Rate: %{customdata[3]:.2f}%<extra></extra>"
            ),
        )
        fig_ap.update_layout(
            coloraxis_showscale=False,
            xaxis_title="Arrival Delay Rate (%)",
            yaxis_title="",
            xaxis_range=[0, max(38, float(ap_plot["delay_rate_pct"].max()) * 1.46)],
        )
        style_fig(
            fig_ap,
            height=max(340, min(520, 120 + len(ap_plot) * 23)),
            title=f"Top {len(ap_plot)} Origin Airports ({ap_dir} · {len(ap_f)} matching)",
            bottom_legend=False,
        )
        fig_ap.update_layout(margin=dict(l=20, r=66))
        st.plotly_chart(fig_ap, width="stretch", config=PLOT_CFG)

        with st.expander(f"Filtered Airport Table ({len(ap_f)} matching airports)"):
            ap_cols = ["ORIGIN_AIRPORT", "ORIGIN_NAME", "ORIGIN_CITY", "ORIGIN_STATE", "eligible", "delay_rate_pct", "cancel_rate_pct", "avg_delay"]
            ap_tbl = ap_f[ap_cols].sort_values("delay_rate_pct", ascending=asc).copy()
            ap_tbl.columns = ["IATA", "Airport", "City", "State", "Eligible", "Delay (%)", "Cancel (%)", "Avg Delay (m)"]
            for c_r in ["Delay (%)", "Cancel (%)", "Avg Delay (m)"]:
                ap_tbl[c_r] = ap_tbl[c_r].round(2)
            st.dataframe(ap_tbl, width="stretch", hide_index=True)
            st.download_button(
                "Download Filtered Airports CSV",
                data=ap_tbl.to_csv(index=False).encode("utf-8"),
                file_name="filtered_airports.csv",
                mime="text/csv",
            )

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
            textfont=dict(family="JetBrains Mono, monospace", size=11.5, color="#FFFFFF"),
            marker=dict(line=dict(color="#FFFFFF", width=2)),
            hovertemplate="<b>%{label}</b><br>Cancelled: %{value:,}<br>Share: %{percent}<extra></extra>",
        )
        fig_cn.add_annotation(
            text=f"<b>{total_canc:,}</b><br><span style='font-size:11px;color:#67657C'>Cancelled</span>",
            showarrow=False,
            font=dict(family="Plus Jakarta Sans, sans-serif", size=14.5, color="#1A1D46"),
        )
        style_fig(fig_cn, height=375, title="Cancellation Reasons (Unknown = 0)", bottom_legend=True)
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
            custom_data=["total_cause_minutes", "positive_minute_flights"],
        )
        fig_cs.update_traces(
            textposition="outside",
            cliponaxis=False,
            textfont=dict(family="JetBrains Mono, monospace", size=10, color="#1A1D46"),
            hovertemplate=(
                "<b>%{y}</b><br>"
                "Share of Delay Minutes: %{x:.2f}%<br>"
                "Total Cause Minutes: %{customdata[0]:,.0f} min<br>"
                "Affected Flights: %{customdata[1]:,}<extra></extra>"
            ),
        )
        fig_cs.update_layout(coloraxis_showscale=False, xaxis_title="Share of Delay Minutes (%)", yaxis_title="", xaxis_range=[0, 72])
        style_fig(fig_cs, height=375, title="Delay Cause Share (1.06M Late)", bottom_legend=False)
        fig_cs.update_layout(margin=dict(l=20, r=58))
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
# PAGE 4: CLASSIFICATION (M4 & M5)
# =============================================================================
elif active_page == "Classification":
    page_header(
        "Modeling · Members 4 & 5 (PySpark ML)",
        "Arrival Delay Classification (>= 15 min)",
        "Class-weighted Logistic Regression vs. Decision Tree (weightCol ≈ 4.14) evaluated on 1.41M chronological flights.",
        "670 Sparse Features · Best F1 0.2822 · ROC-AUC 0.5987",
    )

    cls = data["cls"].copy()

    ctrl_c1, ctrl_c2, ctrl_c3 = st.columns([1.15, 1.0, 1.1], gap="medium")
    subgroup_cls = ctrl_c1.radio("Test Subgroup:", ["Overall", "October", "Nov-Dec"], horizontal=True, key="cls_sub")
    cls_chart_view = ctrl_c2.radio(
        "Comparison Chart:",
        ["Metrics", "ROC-AUC"],
        horizontal=True,
        key="cls_chart_view",
    )
    pick_m = ctrl_c3.selectbox(
        "Confusion Matrix Model:",
        ["Logistic Regression", "Decision Tree", "Baseline"],
    )

    sub_cls = cls[cls["subgroup"] == subgroup_cls].copy()
    n_sub = int(sub_cls["N"].iloc[0])
    pos_rate = float(sub_cls["positive_rate"].iloc[0])
    lr_row = sub_cls[sub_cls["model"] == "Logistic Regression"].iloc[0]
    dt_row = sub_cls[sub_cls["model"] == "Decision Tree"].iloc[0]
    best_f1_row = sub_cls.loc[sub_cls["F1"].idxmax()]
    best_f1_short = "Logistic" if best_f1_row["model"] == "Logistic Regression" else best_f1_row["model"]

    c1, c2, c3, c4 = st.columns(4, gap="medium")
    with c1:
        kpi_card(f"Test Set ({subgroup_cls})", f"{n_sub:,}", f"Late {pos_rate:.2%} · Base Acc {1 - pos_rate:.2%}", P["navy"])
    with c2:
        kpi_card(
            f"Best F1 ({best_f1_short})",
            f"{best_f1_row['F1']:.4f}",
            f"Recall {best_f1_row['recall']:.1%} · TP {int(best_f1_row['TP']):,}",
            P["rose_deep"],
        )
    with c3:
        kpi_card(
            "Logistic ROC-AUC",
            f"{lr_row['roc_auc']:.4f}",
            f"PR-AUC {lr_row['pr_auc']:.4f} · Acc {lr_row['accuracy']:.1%}",
            P["slate"],
        )
    with c4:
        kpi_card(
            "Tree ROC-AUC",
            f"{dt_row['roc_auc']:.4f}",
            f"F1 {dt_row['F1']:.4f} · {dt_row['roc_auc'] - lr_row['roc_auc']:+.4f} vs. LR",
            P["rose"],
        )

    st.markdown(
        '<div class="weighted-banner"><b>Class-Imbalance Weighting Active (M4 &amp; M5 · weightCol = n0/n1 ≈ 4.14):</b> '
        'Both Logistic Regression and Decision Tree are trained with inverse class weights on Jan–Sep (3,463,029 on-time vs. 836,017 late) '
        'to overcome the 0% Recall majority baseline and actively detect delayed flights.</div>',
        unsafe_allow_html=True,
    )

    cl1, cl2 = st.columns([1.12, 1], gap="medium")
    with cl1:
        if cls_chart_view == "ROC-AUC":
            auc_df = cls[cls["model"] != "Baseline"].copy()
            fig_left = px.bar(
                auc_df,
                x="subgroup",
                y="roc_auc",
                color="model",
                barmode="group",
                text_auto=".4f",
                category_orders={"subgroup": ["Overall", "October", "Nov-Dec"]},
                color_discrete_sequence=[P["navy"], P["rose_deep"]],
            )
            fig_left.update_traces(
                textfont=dict(family="JetBrains Mono, monospace", size=10.5),
                hovertemplate="<b>%{fullData.name} · %{x}</b><br>ROC-AUC: %{y:.4f}<extra></extra>",
            )
            fig_left.add_hline(
                y=0.5,
                line_dash="dash",
                line_color="#A87373",
                annotation_text=" Random (0.50) ",
                annotation_position="bottom right",
                annotation_bgcolor="rgba(255, 255, 255, 0.94)",
                annotation_font=dict(family="JetBrains Mono, monospace", size=10, color="#A87373"),
            )
            fig_left.update_layout(yaxis_range=[0.45, 0.66], yaxis_title="ROC-AUC Score", xaxis_title="")
            style_fig(fig_left, height=390, title="ROC-AUC by Test Subgroup (Weighted Models)", bottom_legend=True)
        else:
            m_melt = sub_cls.melt(
                id_vars=["model"],
                value_vars=["accuracy", "precision", "recall", "F1"],
                var_name="Metric",
                value_name="Score",
            )
            m_melt["Metric"] = m_melt["Metric"].map({
                "accuracy": "Accuracy",
                "precision": "Precision",
                "recall": "Recall",
                "F1": "F1 Score",
            })
            fig_left = px.bar(
                m_melt,
                x="model",
                y="Score",
                color="Metric",
                barmode="group",
                text=m_melt["Score"].map(lambda v: f"{v * 100:.0f}%" if v > 0 else "0%"),
                category_orders={"model": ["Baseline", "Logistic Regression", "Decision Tree"]},
                color_discrete_sequence=[P["navy"], P["slate"], P["rose_deep"], P["rose"]],
            )
            fig_left.update_traces(
                textposition="outside",
                cliponaxis=False,
                textfont=dict(family="JetBrains Mono, monospace", size=8.8),
                hovertemplate="<b>%{x} · %{fullData.name}</b><br>Score: %{y:.4f}<extra></extra>",
            )
            fig_left.update_layout(
                bargap=0.22,
                bargroupgap=0.12,
                yaxis_range=[0, 1.04],
                yaxis_title="Score",
                xaxis_title="",
            )
            style_fig(fig_left, height=390, title=f"Classification Metrics — {subgroup_cls}", bottom_legend=True)
        st.plotly_chart(fig_left, width="stretch", config=PLOT_CFG)

    with cl2:
        rm = sub_cls[sub_cls["model"] == pick_m].iloc[0]
        tn, fp, fn, tp = int(rm["TN"]), int(rm["FP"]), int(rm["FN"]), int(rm["TP"])
        cm_n = tn + fp + fn + tp
        short_m = "Logistic Reg." if pick_m == "Logistic Regression" else pick_m
        cm_title = f"Confusion Matrix — {short_m} ({subgroup_cls})"

        z = [[tn, fp], [fn, tp]]
        cell_labels = [["TN", "FP"], ["FN", "TP"]]
        # Compact display prevents 7-digit overflow even on narrow viewports; exact count in hover
        cell_text = [
            [
                f"<b>{fmt_compact(val)}</b><br><span style='font-size:9.5px'>{lbl} ({val / cm_n:.1%})</span>"
                for val, lbl in zip(row_v, row_l)
            ]
            for row_v, row_l in zip(z, cell_labels)
        ]
        custom_exact = [
            [f"{lbl}: {val:,} flights ({val / cm_n:.2%})" for val, lbl in zip(row_v, row_l)]
            for row_v, row_l in zip(z, cell_labels)
        ]
        fig_cm = go.Figure(
            data=go.Heatmap(
                z=z,
                x=["Pred 0 (On-Time)", "Pred 1 (Late)"],
                y=["Actual 0 (On-Time)", "Actual 1 (Late)"],
                text=cell_text,
                customdata=custom_exact,
                texttemplate="%{text}",
                textfont=dict(family="JetBrains Mono, monospace", size=11.5),
                hovertemplate="<b>%{y} · %{x}</b><br>%{customdata}<extra></extra>",
                colorscale=SCALE_CM,
                showscale=False,
            )
        )
        style_fig(fig_cm, height=390, title=cm_title, bottom_legend=False)
        st.plotly_chart(fig_cm, width="stretch", config=PLOT_CFG)

    disp_cls = sub_cls[["model", "N", "TP", "TN", "FP", "FN", "accuracy", "precision", "recall", "F1", "roc_auc", "pr_auc"]].copy()
    disp_cls.columns = ["Model", "N", "TP", "TN", "FP", "FN", "Acc", "Prec", "Rec", "F1", "ROC-AUC", "PR-AUC"]
    for col_f in ["Acc", "Prec", "Rec", "F1", "ROC-AUC", "PR-AUC"]:
        disp_cls[col_f] = disp_cls[col_f].round(4)
    st.dataframe(disp_cls, width="stretch", hide_index=True)

    st.markdown('<div class="sec-title">Feature Importance & Classification Takeaways</div>', unsafe_allow_html=True)
    fi_col, txt_col = st.columns([1.12, 1], gap="medium")
    with fi_col:
        fi_df = pd.DataFrame([
            {"Feature": "Scheduled Departure Hour", "Importance (%)": 61.5843},
            {"Feature": "Month (Seasonality)", "Importance (%)": 10.9034},
            {"Feature": "Airline: Delta (DL)", "Importance (%)": 8.2142},
            {"Feature": "Airline: Southwest (WN)", "Importance (%)": 5.1712},
            {"Feature": "Scheduled Arrival Hour", "Importance (%)": 4.7831},
            {"Feature": "Day of Week", "Importance (%)": 2.6093},
            {"Feature": "Airline: Spirit (NK)", "Importance (%)": 2.2607},
            {"Feature": "Airline: Alaska (AS)", "Importance (%)": 2.1771},
            {"Feature": "Dest Airport: LaGuardia (LGA)", "Importance (%)": 0.5355},
            {"Feature": "Origin Airport: LaGuardia (LGA)", "Importance (%)": 0.4105},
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
        fig_fi.update_traces(
            textposition="outside",
            cliponaxis=False,
            textfont=dict(family="JetBrains Mono, monospace", size=10, color="#1A1D46"),
            hovertemplate="<b>%{y}</b><br>Split Importance: %{x:.4f}%<extra></extra>",
        )
        fig_fi.update_layout(coloraxis_showscale=False, yaxis_title="", xaxis_title="Split Importance (%)", xaxis_range=[0, 82])
        style_fig(fig_fi, height=410, title="Top 10 Weighted Decision Tree Features (M5)", bottom_legend=False)
        fig_fi.update_layout(margin=dict(l=20, r=52))
        st.plotly_chart(fig_fi, width="stretch", config=PLOT_CFG)

    with txt_col:
        st.markdown(
            """
            <div class="note-box note-rose" style="min-height: 410px; margin-top: 0;">
            <b>Key Classification Takeaways (M4 & M5)</b><br><br>
            <b>1. Overcoming the Accuracy Paradox (<code>weightCol ≈ 4.14</code>):</b><br>
            The Majority Baseline scores <code>83.93%</code> accuracy with <code>0.00</code> F1 (0 delays caught). Inverse class weighting enables Logistic Regression to catch <b>92,227</b> delays (<code>40.55%</code> Recall, <code>0.2822</code> F1) and Decision Tree to catch <b>45,271</b> delays (<code>19.91%</code> Recall, <code>0.2101</code> F1).<br><br>
            <b>2. Recall vs. Accuracy Trade-off:</b><br>
            Logistic Regression leads overall in <code>F1</code> (<code>0.2822</code>) and <code>ROC-AUC</code> (<code>0.5987</code>) with 2× higher Recall, while Decision Tree preserves higher overall accuracy (<code>75.94%</code> vs. <code>66.84%</code>) and higher October ROC-AUC (<code>0.6091</code>).<br><br>
            <b>3. Richer Multi-Feature Splits:</b><br>
            Class weighting distributes tree importance across Departure Hour (<code>61.6%</code>), Month (<code>10.9%</code>), Carriers (<code>DL</code>, <code>WN</code>, <code>NK</code>, <code>AS</code>), Arrival Hour (<code>4.8%</code>), Day of Week (<code>2.6%</code>), and <code>LGA</code>.
            </div>
            """,
            unsafe_allow_html=True,
        )

# =============================================================================
# PAGE 5: REGRESSION (M6 & M7)
# =============================================================================
elif active_page == "Regression":
    page_header(
        "Modeling · Members 6 & 7 (PySpark ML)",
        "Arrival Delay Duration Regression (minutes)",
        "Linear Regression vs. Decision Tree Regressor benchmarked against the constant train-mean baseline (12.60 min).",
        "Best MAE 14.61m · Best RMSE 34.75m",
    )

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
        kpi_card("Train-Mean Baseline", f"{base_r['MAE']:.2f} min", "Constant 12.60m train mean", P["muted"])
    with r4:
        kpi_card("Clipped Linear Preds", f"{int(lin_r['clipped_count']):,}", "Raw < 0 clipped at 0 · Tree: 0", P["rose_deep"])

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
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
        fig_mae.update_traces(
            textfont=dict(family="JetBrains Mono, monospace", size=10.5),
            hovertemplate="<b>%{fullData.name} · %{x}</b><br>MAE: %{y:.3f} min<extra></extra>",
        )
        fig_mae.update_layout(yaxis_title="MAE (minutes · lower is better)", xaxis_title="")
        style_fig(fig_mae, height=375, title="MAE Comparison by Subgroup", bottom_legend=True)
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
        fig_rmse.update_traces(
            textfont=dict(family="JetBrains Mono, monospace", size=10.5),
            hovertemplate="<b>%{fullData.name} · %{x}</b><br>RMSE: %{y:.3f} min<extra></extra>",
        )
        fig_rmse.update_layout(yaxis_title="RMSE (minutes · lower is better)", xaxis_title="")
        style_fig(fig_rmse, height=375, title="RMSE Comparison by Subgroup", bottom_legend=True)
        st.plotly_chart(fig_rmse, width="stretch", config=PLOT_CFG)

    disp_reg = sub_reg.copy()
    for c_f in ["MAE", "RMSE", "R2"]:
        if c_f in disp_reg.columns:
            disp_reg[c_f] = disp_reg[c_f].round(4)
    st.dataframe(disp_reg, width="stretch", hide_index=True)

    sc_img = ASSETS_DIR / "scatter_actual_vs_predicted.png"
    er_img = ASSETS_DIR / "error_distribution.png"
    if sc_img.exists() and er_img.exists():
        st.markdown('<div class="sec-title">Original PySpark Diagnostic Exports (Member 7)</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="sec-desc">Static Matplotlib figures exported directly from Member 7\'s PySpark evaluation notebook over the 1.41M test set (preserved in original diagnostic colors).</div>',
            unsafe_allow_html=True,
        )
        v1, v2 = st.columns(2, gap="medium")
        with v1:
            st.image(str(sc_img), width="stretch")
            st.markdown(
                '<div class="img-caption"><b>Actual vs. Predicted (Deterministic Sample):</b> Original PySpark Matplotlib export comparing Linear Regression and Decision Tree predictions against the y = x reference line.</div>',
                unsafe_allow_html=True,
            )
        with v2:
            st.image(str(er_img), width="stretch")
            st.markdown(
                '<div class="img-caption"><b>Error Distribution (All 1.41M Test Flights):</b> Original PySpark Matplotlib export showing Spark-aggregated residuals (predicted minus actual minutes, clipped at ±150 min).</div>',
                unsafe_allow_html=True,
            )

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
# PAGE 6: SUMMARY & VIVA
# =============================================================================
elif active_page == "Summary & Viva":
    page_header(
        "Executive Wrap-Up · Defense Reference",
        "Key Takeaways & Viva Q&A",
        "Core technical conclusions across all 7 members and concise answers to anticipated defense questions.",
        "Historical Analysis · Zero Leakage",
    )

    st.markdown('<div class="sec-title">3 Core Project Takeaways</div>', unsafe_allow_html=True)
    e1, e2, e3 = st.columns(3, gap="medium")
    with e1:
        st.markdown(
            """<div class="stage-card">
            <span class="stage-badge">01 · SCALE & INTEGRITY</span>
            <h4>Zero Silent Data Loss</h4>
            <p>Processed all <b>5,819,079</b> flights (592.4 MB) in PySpark without Pandas conversion. Three broadcast <code>LEFT</code> joins preserved all <b>486,165</b> October numeric-ID flights transparently.</p>
            </div>""",
            unsafe_allow_html=True,
        )
    with e2:
        st.markdown(
            """<div class="stage-card">
            <span class="stage-badge stage-badge-rose">02 · ANALYTICS</span>
            <h4>Propagation Drives Delays</h4>
            <p>Delays surge <b>3.6×</b> from 05:00 AM (7.27%) to 20:00 PM (26.32%). Late Aircraft + Airline operations cause <b>72%</b> of delay minutes, while Weather drives <b>54.3%</b> of cancellations.</p>
            </div>""",
            unsafe_allow_html=True,
        )
    with e3:
        st.markdown(
            """<div class="stage-card">
            <span class="stage-badge">03 · ML HONESTY</span>
            <h4>Limits of Pre-Departure ML</h4>
            <p>Under strict chronological testing with zero leakage, class-weighted schedules catch 92K+ delays (<code>F1 0.2822</code>, <code>ROC-AUC 0.5987</code>) while <code>R² ≈ 0</code> — proving live weather &amp; turnaround feeds are essential.</p>
            </div>""",
            unsafe_allow_html=True,
        )

    st.markdown('<div class="sec-title">Defense / Viva Quick Reference</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-desc">Select any question below to review the concise, evidence-backed explanation.</div>', unsafe_allow_html=True)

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
            "Why did reduceByKey outperform groupByKey by 4.78× uncached / 1.70× cached?",
            "Both are Wide transformations requiring a Shuffle, but reduceByKey performs map-side local combining inside each partition first (sending at most 14 airline tuples per partition), whereas groupByKey shuffles all 5.71M raw (airline, (delay, 1)) pairs across partitions (0.594s vs 2.842s uncached; 7.146s vs 12.135s cached in local[*] mode).",
        ),
        (
            "Why did we use handleInvalid='keep' in StringIndexer instead of 'skip'?",
            "In October (inside the chronological Test set), all 482,878 eligible flights have ORIGIN_CAT='UNKNOWN' and DEST_CAT='UNKNOWN', which never appeared in Jan–Sep training. Using 'skip' would have dropped all of October from evaluation; 'keep' routes unseen categories safely into an extra bucket.",
        ),
        (
            "How did we handle Class Imbalance (80.5% On-Time vs. 19.5% Late) and the Accuracy Paradox?",
            "The Majority Baseline gets 83.93% Accuracy with 0.00 F1 (0 delays caught) — a textbook Accuracy Paradox. Both Member 4 (Logistic Regression) and Member 5 (Decision Tree) applied inverse class weighting (weightCol = n0/n1 ≈ 4.14) on training data only. This lifted Logistic Regression to 92,227 True Positives (40.55% Recall, 0.2822 F1, 0.5987 ROC-AUC) and Decision Tree to 45,271 True Positives (19.91% Recall, 0.2101 F1, 0.5695 ROC-AUC), highlighting the classic Recall vs. Accuracy trade-off.",
        ),
        (
            "Why is R² near zero / slightly negative in Regression (and why did we clip at 0)?",
            "Exact arrival delay duration depends heavily on live weather, ATC holds, and inbound aircraft delays unknown before departure — so even in the lab's Spark ML example, linear R² can be slightly negative. Clipping Linear Regression's 15,408 negative predictions at 0 aligns them with the non-negative delay_minutes target.",
        ),
    ]
    for q, a in qas:
        with st.expander(q):
            st.write(a)
