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
    page_title="Flight Deck 2015 | Apache Spark Aviation Analytics",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =============================================================================
# Signature Theme CSS — "FLIGHT DECK · OBSIDIAN & RUNWAY GOLD"
# =============================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&display=swap');

    :root {
        --bg-canvas: #080A0F;
        --bg-surface: #111622;
        --bg-elevated: #161C2B;
        --border-hairline: rgba(148, 163, 184, 0.13);
        --border-strong: rgba(148, 163, 184, 0.22);
        --gold: #F5A623;
        --gold-soft: #FBBF24;
        --cyan: #22D3EE;
        --emerald: #10B981;
        --crimson: #F43F5E;
        --text-primary: #F8FAFC;
        --text-secondary: #94A3B8;
        --text-muted: #64748B;
    }

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        color: var(--text-primary);
    }

    /* Subtle architectural telemetry grid on app canvas */
    .stApp {
        background-color: #080A0F;
        background-image:
            radial-gradient(ellipse 80% 40% at 50% -10%, rgba(245, 166, 35, 0.08), transparent 60%),
            radial-gradient(rgba(148, 163, 184, 0.055) 1px, transparent 1px);
        background-size: 100% 100%, 26px 26px;
    }

    /* CRITICAL FIX: Completely transparent, non-blocking top header — ZERO hero slicing! */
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
    }

    /* Clean generous top clearance so hero sits completely unclipped */
    .block-container {
        padding-top: 2.2rem !important;
        padding-bottom: 2.8rem !important;
        padding-left: 2rem !important;
        padding-right: 2rem !important;
        max-width: 1460px;
    }

    /* Sidebar — Mission Control Manifest */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0C0F17 0%, #080A0F 100%);
        border-right: 1px solid rgba(148, 163, 184, 0.12);
    }
    section[data-testid="stSidebar"] > div {
        padding-top: 1.4rem;
    }
    .sb-brand {
        display: flex;
        align-items: center;
        gap: 11px;
        padding: 4px 2px 14px 2px;
        border-bottom: 1px solid rgba(148, 163, 184, 0.12);
        margin-bottom: 16px;
    }
    .sb-logo {
        width: 36px;
        height: 36px;
        border-radius: 10px;
        background: linear-gradient(135deg, rgba(245, 166, 35, 0.22), rgba(245, 166, 35, 0.06));
        border: 1px solid rgba(245, 166, 35, 0.45);
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }
    .sb-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.05rem;
        font-weight: 700;
        color: #F8FAFC;
        letter-spacing: 0.02em;
        line-height: 1.1;
    }
    .sb-sub {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.67rem;
        color: #F5A623;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-top: 2px;
    }
    .sb-section-lbl {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.68rem;
        font-weight: 700;
        letter-spacing: 0.11em;
        text-transform: uppercase;
        color: #64748B;
        margin: 14px 0 8px 0;
    }
    .sb-kv-box {
        background: #111622;
        border: 1px solid rgba(148, 163, 184, 0.11);
        border-radius: 11px;
        padding: 10px 12px;
    }
    .sb-kv {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 3.5px 0;
        border-bottom: 1px solid rgba(148, 163, 184, 0.07);
        font-size: 0.76rem;
    }
    .sb-kv:last-child { border-bottom: none; }
    .sb-k { color: #94A3B8; }
    .sb-v {
        font-family: 'JetBrains Mono', monospace;
        font-variant-numeric: tabular-nums;
        color: #F8FAFC;
        font-weight: 600;
        font-size: 0.74rem;
    }
    .sb-v-gold { color: #FBBF24; }
    .sb-v-cyan { color: #22D3EE; }
    .roster-row {
        display: flex;
        align-items: center;
        gap: 9px;
        padding: 4px 2px;
        border-bottom: 1px solid rgba(148, 163, 184, 0.07);
        font-size: 0.77rem;
    }
    .roster-row:last-child { border-bottom: none; }
    .roster-id {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.68rem;
        font-weight: 700;
        color: #FBBF24;
        background: rgba(245, 166, 35, 0.12);
        border: 1px solid rgba(245, 166, 35, 0.3);
        padding: 1px 6px;
        border-radius: 5px;
        min-width: 28px;
        text-align: center;
    }
    .roster-role { color: #CBD5E1; font-size: 0.77rem; }
    .sb-foot {
        margin-top: 14px;
        padding: 9px 11px;
        border-radius: 9px;
        background: rgba(16, 185, 129, 0.07);
        border: 1px solid rgba(16, 185, 129, 0.22);
        font-size: 0.72rem;
        color: #94A3B8;
        line-height: 1.45;
    }
    .sb-foot b { color: #34D399; }

    /* Signature Hero Banner — Flight Operations Control Header */
    .hero-shell {
        position: relative;
        background:
            radial-gradient(circle at 92% 18%, rgba(245, 166, 35, 0.16), transparent 40%),
            radial-gradient(circle at 12% 95%, rgba(34, 211, 238, 0.09), transparent 45%),
            linear-gradient(135deg, #101521 0%, #0D111B 58%, #131826 100%);
        border: 1px solid rgba(245, 166, 35, 0.24);
        border-radius: 16px;
        padding: 22px 26px;
        margin-bottom: 18px;
        box-shadow: 0 14px 36px rgba(0, 0, 0, 0.45);
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 24px;
        overflow: hidden;
    }
    .hero-shell::before {
        content: "";
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 2px;
        background: linear-gradient(90deg, #F5A623 0%, rgba(245, 166, 35, 0.35) 55%, rgba(34, 211, 238, 0.5) 100%);
    }
    .hero-left { flex: 1; min-width: 0; }
    .hero-telemetry {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.70rem;
        font-weight: 600;
        letter-spacing: 0.11em;
        text-transform: uppercase;
        color: #FBBF24;
        margin-bottom: 8px;
    }
    .live-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #10B981;
        box-shadow: 0 0 8px #10B981;
        display: inline-block;
    }
    .hero-title {
        font-family: 'Space Grotesk', sans-serif;
        color: #F8FAFC;
        font-size: 1.62rem;
        font-weight: 700;
        letter-spacing: -0.02em;
        margin: 0 0 6px 0;
        line-height: 1.2;
    }
    .hero-title span { color: #F5A623; }
    .hero-sub {
        color: #94A3B8;
        font-size: 0.87rem;
        line-height: 1.5;
        margin: 0 0 13px 0;
        max-width: 740px;
    }
    .pill-row { display: flex; flex-wrap: wrap; gap: 7px; }
    .pill {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: rgba(8, 10, 15, 0.65);
        border: 1px solid rgba(148, 163, 184, 0.18);
        color: #CBD5E1;
        padding: 4px 10px;
        border-radius: 7px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.70rem;
        font-weight: 600;
    }
    .pill-gold { border-color: rgba(245, 166, 35, 0.45); color: #FCD34D; background: rgba(245, 166, 35, 0.08); }
    .pill-emerald { border-color: rgba(16, 185, 129, 0.45); color: #6EE7B7; background: rgba(16, 185, 129, 0.08); }
    .pill-cyan { border-color: rgba(34, 211, 238, 0.42); color: #67E8F9; background: rgba(34, 211, 238, 0.08); }

    .hero-manifest {
        background: rgba(8, 10, 15, 0.72);
        border: 1px solid rgba(148, 163, 184, 0.16);
        border-radius: 12px;
        padding: 13px 16px;
        min-width: 235px;
        flex-shrink: 0;
    }
    .hm-hdr {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.65rem;
        letter-spacing: 0.12em;
        color: #64748B;
        text-transform: uppercase;
        padding-bottom: 6px;
        margin-bottom: 8px;
        border-bottom: 1px dashed rgba(148, 163, 184, 0.18);
        display: flex;
        justify-content: space-between;
    }
    .hm-row {
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        margin: 5px 0;
    }
    .hm-k { font-size: 0.74rem; color: #94A3B8; }
    .hm-v {
        font-family: 'JetBrains Mono', monospace;
        font-variant-numeric: tabular-nums;
        font-size: 0.84rem;
        font-weight: 700;
        color: #F8FAFC;
    }

    /* Segmented Aviation Navigation Tabs — 6 tabs fit cleanly with ZERO scroll arrows */
    div[data-baseweb="tab-list"] {
        background: #0D111A !important;
        border: 1px solid rgba(148, 163, 184, 0.14) !important;
        border-radius: 12px !important;
        padding: 5px !important;
        gap: 4px !important;
        margin-bottom: 14px !important;
    }
    button[data-baseweb="tab"] {
        background-color: transparent !important;
        border: 1px solid transparent !important;
        border-radius: 8px !important;
        padding: 7px 12px !important;
        color: #94A3B8 !important;
        font-family: 'Space Grotesk', sans-serif !important;
        font-size: 0.82rem !important;
        font-weight: 600 !important;
        white-space: nowrap !important;
        transition: all 0.16s ease !important;
    }
    button[data-baseweb="tab"]:hover {
        color: #F8FAFC !important;
        background: rgba(148, 163, 184, 0.08) !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        background: linear-gradient(135deg, rgba(245, 166, 35, 0.22) 0%, rgba(245, 166, 35, 0.09) 100%) !important;
        border-color: rgba(245, 166, 35, 0.55) !important;
        color: #FBBF24 !important;
        box-shadow: 0 2px 12px rgba(245, 166, 35, 0.14) !important;
    }
    div[data-baseweb="tab-highlight"], div[data-baseweb="tab-border"] { display: none !important; }

    /* Telemetry KPI Cards (Zero Wrapping, Uniform Height, Ambient Corner Glow) */
    .kpi-card {
        background: linear-gradient(180deg, #121826 0%, #0E131F 100%);
        border: 1px solid rgba(148, 163, 184, 0.13);
        border-radius: 13px;
        padding: 15px 17px;
        position: relative;
        overflow: hidden;
        min-height: 112px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.28);
        transition: border-color 0.18s ease, transform 0.18s ease;
    }
    .kpi-card:hover {
        border-color: rgba(245, 166, 35, 0.35);
    }
    .kpi-accent { position: absolute; top: 0; left: 0; right: 0; height: 2.5px; }
    .kpi-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 6px;
    }
    .kpi-label {
        color: #94A3B8;
        font-size: 0.71rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.07em;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }
    .kpi-code {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.62rem;
        font-weight: 700;
        color: #64748B;
        background: rgba(148, 163, 184, 0.09);
        padding: 1px 6px;
        border-radius: 4px;
        flex-shrink: 0;
    }
    .kpi-value {
        font-family: 'JetBrains Mono', monospace;
        font-variant-numeric: tabular-nums;
        color: #F8FAFC;
        font-size: clamp(1.16rem, 1.42vw, 1.48rem);
        font-weight: 700;
        line-height: 1.2;
        white-space: nowrap;
        margin: 6px 0 4px 0;
    }
    .kpi-sub {
        color: #94A3B8;
        font-size: 0.75rem;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    /* Section Headings */
    .sec-title {
        font-family: 'Space Grotesk', sans-serif;
        color: #F8FAFC;
        font-size: 1.08rem;
        font-weight: 700;
        letter-spacing: -0.01em;
        margin: 20px 0 3px 0;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .sec-title::before {
        content: "";
        display: inline-block;
        width: 3px;
        height: 16px;
        border-radius: 2px;
        background: #F5A623;
    }
    .sec-desc { color: #94A3B8; font-size: 0.83rem; margin-bottom: 12px; }

    /* Framed Glass-Cockpit Plotly Chart Containers */
    div[data-testid="stPlotlyChart"] {
        background: #111622;
        border: 1px solid rgba(148, 163, 184, 0.13);
        border-radius: 14px;
        padding: 6px 6px 2px 6px;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.30);
        overflow: hidden;
    }

    /* Pipeline & Executive Summary Cards */
    .pipe-card {
        background: linear-gradient(180deg, #121826 0%, #0E131F 100%);
        border: 1px solid rgba(148, 163, 184, 0.13);
        border-radius: 13px;
        padding: 16px 18px;
        min-height: 172px;
        display: flex;
        flex-direction: column;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.24);
    }
    .pipe-badge {
        display: inline-block;
        align-self: flex-start;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.68rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        padding: 3px 8px;
        border-radius: 6px;
        margin-bottom: 9px;
    }
    .pipe-card h4 {
        font-family: 'Space Grotesk', sans-serif;
        color: #F8FAFC;
        font-size: 0.96rem;
        margin: 0 0 6px 0;
    }
    .pipe-card p { color: #94A3B8; font-size: 0.81rem; line-height: 1.52; margin: 0; }

    /* Callout Insight Boxes */
    .insight-box {
        background: #111622;
        border: 1px solid rgba(148, 163, 184, 0.14);
        border-left: 3.5px solid #22D3EE;
        border-radius: 12px;
        padding: 15px 18px;
        margin: 12px 0;
        color: #CBD5E1;
        font-size: 0.84rem;
        line-height: 1.62;
        min-height: 166px;
    }
    .insight-compact { min-height: auto; }
    .insight-gold {
        border-left-color: #F5A623;
        background: linear-gradient(90deg, rgba(245, 166, 35, 0.07) 0%, #111622 35%);
    }
    .insight-emerald {
        border-left-color: #10B981;
        background: linear-gradient(90deg, rgba(16, 185, 129, 0.07) 0%, #111622 35%);
    }
    .insight-box b { color: #F8FAFC; }
    .insight-box code {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.78rem;
        background: rgba(245, 166, 35, 0.12);
        color: #FCD34D;
        padding: 1px 5px;
        border-radius: 4px;
    }

    /* Active Weighted Tree Telemetry Pill */
    .weighted-pill {
        background: rgba(16, 185, 129, 0.10);
        border: 1px solid rgba(16, 185, 129, 0.42);
        color: #A7F3D0;
        border-radius: 10px;
        padding: 9px 14px;
        font-size: 0.82rem;
        margin: 4px 0 12px 0;
    }

    /* Dark-Mode Framed Original PySpark Diagnostic Plots on Tab 5 */
    div[data-testid="stImage"] {
        background: #111622;
        border-radius: 14px;
        padding: 12px;
        border: 1px solid rgba(148, 163, 184, 0.14);
        min-height: 335px;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.30);
    }
    div[data-testid="stImage"] img {
        border-radius: 8px;
        max-height: 310px;
        width: 100%;
        object-fit: contain;
        filter: invert(0.925) hue-rotate(180deg) saturate(1.22) contrast(1.06);
    }

    /* Expanders & DataFrames */
    div[data-testid="stExpander"] {
        background: #111622;
        border: 1px solid rgba(148, 163, 184, 0.13);
        border-radius: 11px;
    }
    div[data-testid="stDataFrame"] {
        border: 1px solid rgba(148, 163, 184, 0.14);
        border-radius: 12px;
        overflow: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# =============================================================================
# Brand Palette, Bespoke Colorscales & Helpers
# =============================================================================
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
ASSETS_DIR = BASE_DIR / "assets"

PLOT_CFG = {"displayModeBar": False}

MONTH_NAMES = {
    1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun",
    7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec",
}
DAY_NAMES = {1: "Mon", 2: "Tue", 3: "Wed", 4: "Thu", 5: "Fri", 6: "Sat", 7: "Sun"}

# Disciplined Obsidian & Runway Gold Brand System
C = {
    "gold": "#F5A623",       # Primary signature accent (Runway Gold / Spark)
    "gold_lt": "#FBBF24",
    "cyan": "#22D3EE",       # Secondary telemetry accent (Airspace Cyan)
    "cyan_dk": "#0891B2",
    "emerald": "#10B981",    # Cleared / On-time / Exact match
    "crimson": "#F43F5E",    # Disruption / Alert / Cancellations
    "slate": "#64748B",      # Neutral structural / Constant baseline
}

# Bespoke Brand Plotly Colorscales
SCALE_THERMAL = [[0.0, "#1E3A5F"], [0.35, "#22D3EE"], [0.70, "#F5A623"], [1.0, "#F43F5E"]]
SCALE_GOLD = [[0.0, "#1E293B"], [0.45, "#0891B2"], [0.80, "#F5A623"], [1.0, "#FBBF24"]]
SCALE_CYAN = [[0.0, "#132238"], [0.55, "#0891B2"], [1.0, "#22D3EE"]]
SCALE_EMERALD = [[0.0, "#0F2922"], [0.55, "#059669"], [1.0, "#34D399"]]
SCALE_ALERT = [[0.0, "#2E1A23"], [0.50, "#E11D48"], [1.0, "#F5A623"]]
SCALE_CM = [[0.0, "#0E131F"], [0.35, "#164E63"], [0.72, "#0891B2"], [1.0, "#F5A623"]]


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


def kpi_card(label: str, value: str, sub: str, accent: str = C["gold"], code: str = ""):
    code_html = f'<span class="kpi-code">{code}</span>' if code else ""
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-accent" style="background: linear-gradient(90deg, {accent}, transparent 88%);"></div>
            <div class="kpi-top">
                <div class="kpi-label">{label}</div>
                {code_html}
            </div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_fig(fig: go.Figure, height: int = 385, title: str | None = None, bottom_legend: bool = True):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0, 0, 0, 0)",
        plot_bgcolor="rgba(0, 0, 0, 0)",
        font=dict(family="Plus Jakarta Sans, sans-serif", color="#CBD5E1", size=12),
        height=height,
        margin=dict(l=20, r=22, t=50 if title else 20, b=58 if bottom_legend else 30),
        hoverlabel=dict(bgcolor="#0B0E17", bordercolor="#F5A623", font=dict(color="#F8FAFC", size=12)),
        legend=dict(
            title_text="",
            orientation="h",
            yanchor="top",
            y=-0.18,
            xanchor="center",
            x=0.5,
            font=dict(size=11, color="#CBD5E1"),
        ),
    )
    if title:
        fig.update_layout(
            title=dict(
                text=title,
                font=dict(family="Space Grotesk, sans-serif", size=14.5, color="#F8FAFC"),
                x=0.02,
                y=0.95,
            )
        )
    fig.update_xaxes(gridcolor="rgba(148, 163, 184, 0.08)", zerolinecolor="rgba(148, 163, 184, 0.14)", automargin=True)
    fig.update_yaxes(gridcolor="rgba(148, 163, 184, 0.08)", zerolinecolor="rgba(148, 163, 184, 0.14)", automargin=True)
    return fig


data = load_data()

total_sched = int(data["time_month"]["flights"].sum())
total_elig = int(data["time_month"]["eligible"].sum())
total_late = int(data["time_month"]["late"].sum())
total_canc = int(data["time_month"]["cancelled"].sum())
total_diverted = total_sched - total_elig - total_canc
oct_unmatched = int(data["time_month"].loc[data["time_month"]["MONTH"] == 10, "flights"].iloc[0])

# =============================================================================
# Sidebar — Mission Control Manifest
# =============================================================================
with st.sidebar:
    st.markdown(
        """
        <div class="sb-brand">
            <div class="sb-logo">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#F5A623" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>
                </svg>
            </div>
            <div>
                <div class="sb-title">FLIGHT DECK</div>
                <div class="sb-sub">US DOT · BTS 2015</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sb-section-lbl">Dataset Contract</div>', unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="sb-kv-box">
            <div class="sb-kv"><span class="sb-k">Raw Volume</span><span class="sb-v sb-v-gold">592.4 MB</span></div>
            <div class="sb-kv"><span class="sb-k">Scheduled</span><span class="sb-v">{total_sched:,}</span></div>
            <div class="sb-kv"><span class="sb-k">ML Eligible</span><span class="sb-v sb-v-cyan">{total_elig:,}</span></div>
            <div class="sb-kv"><span class="sb-k">Airlines / IATA</span><span class="sb-v">14 · 322</span></div>
            <div class="sb-kv"><span class="sb-k">Train (Jan–Sep)</span><span class="sb-v">4,299,046</span></div>
            <div class="sb-kv"><span class="sb-k">Test (Oct–Dec)</span><span class="sb-v">1,414,962</span></div>
            <div class="sb-kv"><span class="sb-k">ML Features</span><span class="sb-v sb-v-gold">670 dims</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sb-section-lbl">7-Member Crew Roster</div>', unsafe_allow_html=True)
    roster = [
        ("M1", "Data Foundation & Parquet"),
        ("M2", "Basic RDD & Time Patterns"),
        ("M3", "Advanced RDD & Spark SQL"),
        ("M4", "ML Base & Logistic Reg."),
        ("M5", "Decision Tree & Cls. Eval"),
        ("M6", "Feature Pipeline & Linear"),
        ("M7", "Reg. Tree & Reg. Eval"),
    ]
    st.markdown(
        '<div class="sb-kv-box">'
        + "".join(
            f'<div class="roster-row"><span class="roster-id">{m}</span><span class="roster-role">{r}</span></div>'
            for m, r in roster
        )
        + "</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="sb-foot">
            <b>● Spark-Aggregated Mode</b><br>
            Powered by 9 pre-aggregated Spark CSVs — zero raw Pandas loading.
        </div>
        """,
        unsafe_allow_html=True,
    )

# =============================================================================
# Signature Hero Header (Zero Clipping, Telemetry Readout)
# =============================================================================
st.markdown(
    f"""
    <div class="hero-shell">
        <div class="hero-left">
            <div class="hero-telemetry">
                <span class="live-dot"></span>
                APACHE SPARK 4.0 · DISTRIBUTED ANALYTICS &amp; CHRONOLOGICAL ML
            </div>
            <div class="hero-title">2015 U.S. Flight Delays &amp; <span>Cancellations</span></div>
            <div class="hero-sub">
                End-to-end PySpark engineering across 5.82 million commercial flights — covering RDD &amp; SQL analytics,
                leakage-free chronological modeling, and the October BTS airport-code shift audit.
            </div>
            <div class="pill-row">
                <span class="pill pill-emerald">✔ M2 ↔ M3 12/12 Exact Match</span>
                <span class="pill pill-gold">⚠ Oct Shift Audited (486,165 rows)</span>
                <span class="pill pill-cyan">⚡ 8.17× reduceByKey Speedup</span>
                <span class="pill">📊 9 Spark CSVs · 4 ML Models</span>
            </div>
        </div>
        <div class="hero-manifest">
            <div class="hm-hdr"><span>FLIGHT TELEMETRY</span><span>FY 2015</span></div>
            <div class="hm-row"><span class="hm-k">Total Flights</span><span class="hm-v">{total_sched:,}</span></div>
            <div class="hm-row"><span class="hm-k">Delay Rate</span><span class="hm-v" style="color:#FBBF24;">{total_late / total_elig:.2%}</span></div>
            <div class="hm-row"><span class="hm-k">Best ROC-AUC</span><span class="hm-v" style="color:#22D3EE;">0.5992</span></div>
            <div class="hm-row"><span class="hm-k">Best Reg MAE</span><span class="hm-v" style="color:#10B981;">14.61 min</span></div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# =============================================================================
# 6 Segmented Tabs — Fit Cleanly in 1 Row at 1280px
# =============================================================================
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🏠 Overview",
    "⏱️ Time (M2)",
    "🛫 Airlines & Airports",
    "🎯 Classification",
    "📈 Regression",
    "🎓 Summary & Viva",
])

# =============================================================================
# TAB 1: OVERVIEW & DATA FOUNDATION (M1)
# =============================================================================
with tab1:
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        kpi_card("Scheduled Flights", f"{total_sched:,}", "592.4 MB CSV · 0 duplicates", C["cyan"], "SCHED")
    with k2:
        kpi_card("Eligible Arrivals", f"{total_elig:,}", f"{total_elig / total_sched:.2%} of scheduled", C["emerald"], "ELIG")
    with k3:
        kpi_card("Delayed (>= 15 min)", f"{total_late:,}", f"{total_late / total_elig:.2%} of eligible", C["gold"], "DEL15")
    with k4:
        kpi_card("Cancelled Flights", f"{total_canc:,}", f"{total_canc / total_sched:.2%} · 54.3% Weather", C["crimson"], "CANC")

    st.markdown('<div class="sec-title">7-Member Distributed Pipeline Architecture</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-desc">Single source of truth: Member 1 publishes enriched Parquet once; analytics and ML teams consume it downstream without re-cleaning.</div>', unsafe_allow_html=True)

    p1, p2, p3, p4 = st.columns(4)
    with p1:
        st.markdown(
            """<div class="pipe-card">
            <span class="pipe-badge" style="background:rgba(34,211,238,0.14);color:#22D3EE;border:1px solid rgba(34,211,238,0.3);">MEMBER 1</span>
            <h4>Data Foundation</h4>
            <p>Explicit 31-col schema, 3 broadcast LEFT joins (airlines, origin, dest), validated dates/hours, and unique SHA-256 <code>FLIGHT_ID</code>.</p>
            </div>""",
            unsafe_allow_html=True,
        )
    with p2:
        st.markdown(
            """<div class="pipe-card">
            <span class="pipe-badge" style="background:rgba(16,185,129,0.14);color:#34D399;border:1px solid rgba(16,185,129,0.3);">MEMBERS 2 &amp; 3</span>
            <h4>RDD &amp; Spark SQL</h4>
            <p>RDD map, filter, flatMap, reduceByKey vs. groupByKey benchmarks, SQL aggregations, Window rankings, and exact 12-month reconciliation.</p>
            </div>""",
            unsafe_allow_html=True,
        )
    with p3:
        st.markdown(
            """<div class="pipe-card">
            <span class="pipe-badge" style="background:rgba(245,166,35,0.15);color:#FBBF24;border:1px solid rgba(245,166,35,0.35);">MEMBERS 4 &amp; 6</span>
            <h4>Shared ML Prep</h4>
            <p>Filtered 5.71M eligible flights, built both labels, split Jan–Sep vs. Oct–Dec, and fitted a train-only 670-dim Spark ML Pipeline.</p>
            </div>""",
            unsafe_allow_html=True,
        )
    with p4:
        st.markdown(
            """<div class="pipe-card">
            <span class="pipe-badge" style="background:rgba(244,63,94,0.14);color:#FB7185;border:1px solid rgba(244,63,94,0.3);">MEMBERS 4–7</span>
            <h4>4 Models &amp; Eval</h4>
            <p>Logistic Regression, Decision Tree Classifier, Linear Regression, and Decision Tree Regressor benchmarked on identical test IDs.</p>
            </div>""",
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)
    col_fun, col_split = st.columns([1.2, 1])

    with col_fun:
        fun_vals = [total_sched, total_sched - total_canc, total_elig, 4299046, 1414962, total_late]
        fun_txt = [f"{v / 1e6:.2f}M ({v / total_sched:.1%})" for v in fun_vals]
        fig_fun = go.Figure(
            go.Funnel(
                y=[
                    "Scheduled Flights",
                    "Operated (Non-Cancelled)",
                    "Arrival-Eligible (ML)",
                    "Train (Jan–Sep)",
                    "Test (Oct–Dec)",
                    "Delayed >= 15 min",
                ],
                x=fun_vals,
                text=fun_txt,
                textinfo="text",
                textposition="auto",
                textfont=dict(family="JetBrains Mono, monospace", size=11, color="#F8FAFC"),
                marker=dict(color=["#0E7490", "#0891B2", "#22D3EE", "#10B981", "#F5A623", "#F43F5E"]),
                connector=dict(line=dict(color="rgba(148,163,184,0.18)", width=1.2)),
            )
        )
        style_fig(fig_fun, height=380, title="Flight Population & ML Split Funnel", bottom_legend=False)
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
            color_discrete_sequence=[C["emerald"], C["gold"], C["cyan"]],
        )
        fig_sp.update_traces(textposition="outside", textfont=dict(family="JetBrains Mono, monospace", size=10.5))
        fig_sp.update_layout(showlegend=False, yaxis_range=[0, 5450000], xaxis_title="")
        style_fig(fig_sp, height=380, title="Chronological Split & October Shift", bottom_legend=False)
        st.plotly_chart(fig_sp, width="stretch", config=PLOT_CFG)

    c_dq1, c_dq2 = st.columns(2)
    with c_dq1:
        st.markdown(
            f"""
            <div class="insight-box insight-gold">
            <b>⚠️ October Airport Code Shift ({oct_unmatched:,} Scheduled / 482,878 Eligible)</b><br>
            In October 2015, BTS recorded 5-digit numeric airport IDs instead of 3-letter IATA codes.<br>
            • <b>M1:</b> Kept all rows with <code>LEFT</code> joins and flagged <code>ORIGIN_MATCHED = False</code>.<br>
            • <b>M3:</b> Named airport rankings cover <b>11/12 months</b> (October excluded explicitly).<br>
            • <b>M4–M7:</b> Mapped unmatched codes to <code>"UNKNOWN"</code> and evaluated Oct vs. Nov–Dec separately.
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c_dq2:
        st.markdown(
            f"""
            <div class="insight-box">
            <b>✅ Data Hygiene &amp; Anti-Leakage Rules</b><br>
            • <b>Target Nulls ({total_canc + total_diverted:,}):</b> Never filled with <code>0</code> (0 = on-time, null = unknown).<br>
            • <b>Signed Delays:</b> Negative arrival delays kept for analytics; regression uses <code>max(0, delay)</code>.<br>
            • <b>Clock Format:</b> Local <code>HHMM</code> parsed to valid hours <code>0–23</code> (<code>2400 → 0</code>).<br>
            • <b>Zero Leakage:</b> No post-departure fields enter any ML feature vector.
            </div>
            """,
            unsafe_allow_html=True,
        )

# =============================================================================
# TAB 2: TIME PATTERNS (M2 — RDD)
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

    t1, t2, t3, t4 = st.columns(4)
    with t1:
        kpi_card("Worst Delay Month", f"{worst_m['Month']} ({worst_m['delay_rate_pct']:.1f}%)", f"Avg +{worst_m['avg_delay']:.2f}m · Feb cancel 4.8%", C["crimson"], "PEAK")
    with t2:
        kpi_card("Smoothest Month", f"{best_m['Month']} ({best_m['delay_rate_pct']:.1f}%)", f"Avg {best_m['avg_delay']:.2f}m (early arrivals)", C["emerald"], "LOW")
    with t3:
        kpi_card("Peak Delay Hour", f"{int(peak_h['sched_dep_hour']):02d}:00 ({peak_h['delay_rate_pct']:.1f}%)", f"{int(peak_h['eligible']):,} eligible departures", C["gold"], "20:00")
    with t4:
        kpi_card("Quietest Morning", f"{int(calm_h['sched_dep_hour']):02d}:00 ({calm_h['delay_rate_pct']:.1f}%)", "3.6× lower than 20:00 peak", C["cyan"], "05:00")

    st.markdown("<br>", unsafe_allow_html=True)
    ctrl_l, ctrl_r = st.columns([2, 1])
    metric_choice = ctrl_l.radio(
        "Active Temporal Metric:",
        ["Arrival Delay Rate (%)", "Average Signed Delay (min)", "Cancellation Rate (%)"],
        horizontal=True,
    )
    hide_night = ctrl_r.checkbox("Hide overnight hours (00:00–04:00)", value=True)

    m_col, m_short, m_label, m_color, m_fill = {
        "Arrival Delay Rate (%)": ("delay_rate_pct", "Delay Rate (%)", "Arrival Delay Rate (%)", C["gold"], "rgba(245, 166, 35, 0.14)"),
        "Average Signed Delay (min)": ("avg_delay", "Avg Delay (min)", "Average Signed Delay (min)", C["cyan"], "rgba(34, 211, 238, 0.14)"),
        "Cancellation Rate (%)": ("cancel_rate_pct", "Cancel Rate (%)", "Cancellation Rate (%)", C["crimson"], "rgba(244, 63, 94, 0.14)"),
    }[metric_choice]

    # Dual-axis Combo Chart
    fig_combo = make_subplots(specs=[[{"secondary_y": True}]])
    fig_combo.add_trace(
        go.Bar(
            x=tm["Month"],
            y=tm["flights"],
            name="Scheduled Flights",
            marker_color="rgba(148, 163, 184, 0.20)",
            marker_line_color="rgba(148, 163, 184, 0.32)",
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
            textfont=dict(family="JetBrains Mono, monospace", size=10.5, color="#F8FAFC"),
            line=dict(color=m_color, width=3),
            marker=dict(size=8, color=m_color, line=dict(width=2, color="#111622")),
            hovertemplate=f"<b>%{{x}}</b><br>{m_short}: %{{y:.2f}}<extra></extra>",
        ),
        secondary_y=True,
    )
    style_fig(fig_combo, height=385, title=f"Monthly Volume vs. {m_short} (RDD reduceByKey)", bottom_legend=True)
    fig_combo.update_yaxes(title_text="Scheduled Flights", secondary_y=False, showgrid=False)
    y_cfg = {
        "delay_rate_pct": ([0, 30], 5),
        "avg_delay": ([-2, 12], 2),
        "cancel_rate_pct": ([0, 6], 1),
    }[m_col]
    fig_combo.update_yaxes(title_text=m_label, secondary_y=True, range=y_cfg[0], dtick=y_cfg[1])
    st.plotly_chart(fig_combo, width="stretch", config=PLOT_CFG)

    # Bottom Row: Intraday + Day of Week
    col_hr, col_wd = st.columns([1.45, 1])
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
                marker=dict(size=7, color=m_color, line=dict(width=1.5, color="#111622")),
                customdata=th_view[["eligible", "late", "cancelled"]],
                hovertemplate="<b>Hour %{x:02d}:00</b><br>"
                              f"{m_short}: %{{y:.2f}}<br>"
                              "Eligible: %{customdata[0]:,}<br>Late: %{customdata[1]:,}<extra></extra>",
            )
        )
        style_fig(fig_hr, height=360, title=f"Intraday Propagation — {m_short}", bottom_legend=False)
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
            color_continuous_scale=SCALE_GOLD,
            hover_data={"flights": ":,", "eligible": ":,", "late": ":,"},
        )
        fig_wd.update_traces(textposition="outside", textfont=dict(family="JetBrains Mono, monospace", size=10.5))
        fig_wd.update_layout(
            coloraxis_showscale=False,
            xaxis_title="",
            yaxis_title=m_label,
            yaxis_range=[min(0, float(tw[m_col].min()) * 1.2), float(tw[m_col].max()) * 1.18],
        )
        style_fig(fig_wd, height=360, title=f"Day of Week — {m_short}", bottom_legend=False)
        st.plotly_chart(fig_wd, width="stretch", config=PLOT_CFG)

    with st.expander("📋 View Aggregated Monthly RDD Table (time_month.csv)"):
        st.dataframe(
            tm[["MONTH", "Month", "flights", "eligible", "late", "cancelled", "delay_rate", "cancel_rate", "avg_delay"]],
            width="stretch",
            hide_index=True,
        )

# =============================================================================
# TAB 3: AIRLINES, AIRPORTS & CAUSES (M3 — RDD + SQL)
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

    m1_k, m2_k, m3_k, m4_k = st.columns(4)
    with m1_k:
        kpi_card("RDD Speedup", "8.17× faster", "Uncached vs groupByKey", C["gold"], "SPARK")
    with m2_k:
        kpi_card("Cached Speedup", "6.57× faster", "MEMORY_AND_DISK cached", C["cyan"], "CACHE")
    with m3_k:
        kpi_card("M2 ↔ M3 Cross-Check", "12 / 12 Exact", "0 count or rate discrepancy", C["emerald"], "MATCH")
    with m4_k:
        kpi_card("Qualified Airports", "224 / 322", ">= 1,000 eligible · 11/12 mos", C["crimson"], "IATA")

    st.markdown('<div class="sec-title">1. Airline Reliability Quadrant &amp; Ranking (14 Carriers · 12/12 Months)</div>', unsafe_allow_html=True)
    al_sort_by = st.radio(
        "Rank bar chart by:",
        ["delay_rate_pct", "avg_delay", "cancel_rate_pct"],
        horizontal=True,
        format_func=lambda k: {
            "delay_rate_pct": "Arrival Delay Rate (%)",
            "avg_delay": "Average Signed Delay (min)",
            "cancel_rate_pct": "Cancellation Rate (%)",
        }[k],
    )

    c_al1, c_al2 = st.columns([1.1, 1])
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
                    colorscale=SCALE_THERMAL,
                    colorbar=dict(title="Avg Delay (m)", thickness=11, len=0.72, tickfont=dict(size=10)),
                    line=dict(width=1.4, color="#0B0E17"),
                ),
                customdata=al[["AIRLINE_NAME", "delay_rate_pct", "cancel_rate_pct", "avg_delay", "cancelled"]],
                hovertemplate="<b>%{customdata[0]} (%{text})</b><br>"
                              "Eligible: %{x:,}<br>Delay Rate: %{customdata[1]:.2f}%<br>"
                              "Cancel Rate: %{customdata[2]:.2f}%<br>Avg Delay: %{customdata[3]:.2f} min<br>"
                              "Cancelled: %{customdata[4]:,}<extra></extra>",
            )
        )
        # Verified zero-overlap callout label coordinates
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
                arrowcolor="rgba(148, 163, 184, 0.42)",
                ax=ax,
                ay=ay,
                font=dict(family="JetBrains Mono, monospace", size=10, color="#F8FAFC"),
            )
        mean_y = float(al["delay_rate_pct"].mean())
        fig_quad.add_hline(y=mean_y, line_dash="dot", line_color="rgba(245, 166, 35, 0.45)")
        fig_quad.add_annotation(
            x=1010000,
            y=mean_y,
            text=f"Avg {mean_y:.1f}%",
            showarrow=False,
            yshift=-14,
            font=dict(family="JetBrains Mono, monospace", size=9.5, color="#FBBF24"),
        )
        style_fig(fig_quad, height=440, title="Volume vs. Delay Rate (Size = Cancellations)", bottom_legend=False)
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
            color_continuous_scale=SCALE_THERMAL,
            hover_data={"eligible": ":,", "late": ":,", "cancelled": ":,"},
        )
        fig_alb.update_traces(textposition="outside", cliponaxis=False, textfont=dict(family="JetBrains Mono, monospace", size=10))
        fig_alb.update_layout(coloraxis_showscale=False, yaxis_title="", xaxis_title="", xaxis_range=[x_lo, x_hi])
        style_fig(fig_alb, height=440, title="Ranked Carriers (SQL Window Ranking)", bottom_legend=False)
        fig_alb.update_layout(margin=dict(r=44))
        st.plotly_chart(fig_alb, width="stretch", config=PLOT_CFG)

    st.markdown('<div class="sec-title">2. Origin Airport Explorer (Matched IATA · October Excluded)</div>', unsafe_allow_html=True)
    af1, af2, af3, af4 = st.columns([1.15, 1.05, 0.85, 1.15])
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
        color_continuous_scale=SCALE_ALERT if not asc else SCALE_EMERALD,
        hover_data={"ORIGIN_NAME": True, "eligible": ":,", "avg_delay": ":.2f", "cancel_rate_pct": ":.2f"},
    )
    fig_ap.update_traces(textposition="outside", cliponaxis=False, textfont=dict(family="JetBrains Mono, monospace", size=10))
    fig_ap.update_layout(
        coloraxis_showscale=False,
        xaxis_title="Arrival Delay Rate (%)",
        yaxis_title="",
        xaxis_range=[0, max(38, float(ap_plot["delay_rate_pct"].max()) * 1.44)] if len(ap_plot) else [0, 38],
    )
    style_fig(
        fig_ap,
        height=450,
        title=f"Top {len(ap_plot)} Origin Airports ({ap_dir} · {len(ap_f)} matching · 11/12 mos)",
        bottom_legend=False,
    )
    fig_ap.update_layout(margin=dict(r=58))
    st.plotly_chart(fig_ap, width="stretch", config=PLOT_CFG)

    st.markdown('<div class="sec-title">3. Cancellations vs. Delay Drivers</div>', unsafe_allow_html=True)
    cc1, cc2 = st.columns(2)
    with cc1:
        cn = data["cancel"].copy()
        cn_nz = cn[cn["cancelled_flights"] > 0]
        fig_cn = px.pie(
            cn_nz,
            names="cancellation_reason_name",
            values="cancelled_flights",
            hole=0.58,
            color_discrete_sequence=[C["cyan"], C["gold"], C["emerald"], C["crimson"]],
        )
        fig_cn.update_traces(
            textinfo="percent",
            textfont=dict(family="JetBrains Mono, monospace", size=11.5),
            marker=dict(line=dict(color="#111622", width=2)),
        )
        fig_cn.add_annotation(
            text=f"<b>{total_canc:,}</b><br><span style='font-size:11px;color:#94A3B8'>Cancelled</span>",
            showarrow=False,
            font=dict(family="JetBrains Mono, monospace", size=15, color="#F8FAFC"),
        )
        style_fig(fig_cn, height=370, title="Cancellation Reasons (Unknown = 0)", bottom_legend=True)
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
            color_continuous_scale=SCALE_GOLD,
            hover_data={"total_cause_minutes": ":,", "positive_minute_flights": ":,"},
        )
        fig_cs.update_traces(textposition="outside", cliponaxis=False, textfont=dict(family="JetBrains Mono, monospace", size=10))
        fig_cs.update_layout(coloraxis_showscale=False, xaxis_title="Share of Delay Minutes (%)", yaxis_title="", xaxis_range=[0, 70])
        style_fig(fig_cs, height=370, title="Delay Cause Share (1.06M Late Flights)", bottom_legend=False)
        fig_cs.update_layout(margin=dict(r=50))
        st.plotly_chart(fig_cs, width="stretch", config=PLOT_CFG)

    st.markdown(
        """
        <div class="insight-box insight-emerald insight-compact">
        <b>Operational Contrast:</b> <b>Weather causes 54.3% of cancellations</b> (48,851 flights), yet accounts for only <b>4.95% of delay minutes</b>.
        Meanwhile, <b>Late Aircraft (39.8%)</b> and <b>Airline Operations (32.2%)</b> drive <b>72% of all delay minutes</b>—explaining why delays cascade into the evening!
        </div>
        """,
        unsafe_allow_html=True,
    )

# =============================================================================
# TAB 4: CLASSIFICATION (M4 & M5)
# =============================================================================
with tab4:
    cls = data["cls"].copy()

    ctrl_c1, ctrl_c2, ctrl_c3 = st.columns([1.15, 1.15, 1.15])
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

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        kpi_card(f"Test Set ({subgroup_cls})", f"{n_sub:,}", "Held-out future months", C["cyan"], "TEST")
    with c2:
        kpi_card("Actual Late Rate", f"{pos_rate:.2%}", f"Majority acc = {1 - pos_rate:.2%}", C["gold"], "BASE")
    with c3:
        kpi_card("Logistic ROC-AUC", f"{lr_auc:.4f}", "Best ranking score", C["emerald"], "M4 LR")
    with c4:
        kpi_card("Tree ROC-AUC", f"{dt_auc:.4f}", f"{dt_auc - lr_auc:+.4f} vs. Logistic", C["crimson"], "M5 DT")

    if show_weighted:
        st.markdown(
            '<div class="weighted-pill"><b>⚡ M5 Weighted Tree Active (Overall Test · weightCol = n0/n1):</b> '
            'Accuracy <b>75.94%</b> · Precision <b>22.24%</b> · Recall <b>19.91%</b> (↑ from 0%) · F1 <b>0.210</b> · True Positives: <b>45,271</b></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown("<br>", unsafe_allow_html=True)

    cl1, cl2 = st.columns([1.12, 1])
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
            color_discrete_sequence=[C["cyan"], C["gold"]],
        )
        fig_auc.update_traces(textfont=dict(family="JetBrains Mono, monospace", size=11))
        fig_auc.add_hline(
            y=0.5,
            line_dash="dash",
            line_color=C["crimson"],
            annotation_text=" Random (0.50) ",
            annotation_position="bottom right",
            annotation_bgcolor="rgba(17, 22, 34, 0.90)",
            annotation_font=dict(family="JetBrains Mono, monospace", size=10, color="#FDA4AF"),
        )
        fig_auc.update_layout(yaxis_range=[0.45, 0.66], yaxis_title="ROC-AUC Score", xaxis_title="")
        style_fig(fig_auc, height=385, title="ROC-AUC: Overall vs. Oct & Nov–Dec", bottom_legend=True)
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
        style_fig(fig_cm, height=385, title=cm_title, bottom_legend=False)
        fig_cm.update_xaxes(tickfont=dict(size=11))
        fig_cm.update_yaxes(tickfont=dict(size=11))
        st.plotly_chart(fig_cm, width="stretch", config=PLOT_CFG)

    disp_cls = sub_cls[["model", "N", "TP", "TN", "FP", "FN", "accuracy", "precision", "recall", "F1", "roc_auc", "pr_auc"]].copy()
    disp_cls.columns = ["Model", "N", "TP", "TN", "FP", "FN", "Acc", "Prec", "Rec", "F1", "ROC-AUC", "PR-AUC"]
    for col_f in ["Acc", "Prec", "Rec", "F1", "ROC-AUC", "PR-AUC"]:
        disp_cls[col_f] = disp_cls[col_f].round(4)
    st.dataframe(disp_cls, width="stretch", hide_index=True)

    st.markdown("<br>", unsafe_allow_html=True)
    fi_col, txt_col = st.columns([1.12, 1])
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
            color_continuous_scale=SCALE_GOLD,
        )
        fig_fi.update_traces(textposition="outside", cliponaxis=False, textfont=dict(family="JetBrains Mono, monospace", size=10.5))
        fig_fi.update_layout(coloraxis_showscale=False, yaxis_title="", xaxis_title="Split Importance (%)", xaxis_range=[0, 126])
        style_fig(fig_fi, height=345, title="Top Decision Tree Features (M5 · Exact Spark Split)", bottom_legend=False)
        fig_fi.update_layout(margin=dict(r=44))
        st.plotly_chart(fig_fi, width="stretch", config=PLOT_CFG)

    with txt_col:
        st.markdown(
            """
            <div class="insight-box insight-gold" style="min-height: 353px; margin-top: 0;">
            <b>Key Classification Takeaways (M4 &amp; M5)</b><br><br>
            <b>1. Accuracy Paradox (83.93% Acc, 0.00 F1):</b><br>
            With 80.5% on-time flights in Train and starter regularization at threshold <code>0.5</code>, both models predict <code>0</code> for all flights—matching the Majority Baseline.<br><br>
            <b>2. Ranking Signal Exists:</b><br>
            <code>ROC-AUC</code> shows Logistic Regression (<code>0.599</code>) beats Decision Tree (<code>0.575</code>) and random chance (<code>0.500</code>).<br><br>
            <b>3. Departure Hour Dominates (95.7%):</b><br>
            Directly mirrors Tab 2's intraday propagation curve. Flip the <b>Weighted Tree toggle</b> above to see True Positives jump from <code>0 → 45,271</code>!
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

    r1, r2, r3, r4 = st.columns(4)
    with r1:
        kpi_card("Best MAE (Tree)", f"{tree_r['MAE']:.2f} min", f"{tree_r['MAE'] - base_r['MAE']:.2f}m vs. baseline", C["emerald"], "M7 DT")
    with r2:
        kpi_card("Best RMSE (Linear)", f"{lin_r['RMSE']:.2f} min", f"R² = {lin_r['R2']:.4f}", C["cyan"], "M6 LR")
    with r3:
        kpi_card("Train-Mean Baseline", f"{base_r['MAE']:.2f} MAE", "Constant 12.60 min from train", C["slate"], "BASE")
    with r4:
        kpi_card("Clipped Linear Preds", f"{int(lin_r['clipped_count']):,}", "Raw < 0 clipped at 0 · Tree: 0", C["gold"], "CLIP")

    st.markdown("<br>", unsafe_allow_html=True)
    rg1, rg2 = st.columns(2)
    with rg1:
        fig_mae = px.bar(
            reg,
            x="subgroup",
            y="MAE",
            color="model",
            barmode="group",
            text_auto=".2f",
            category_orders={"subgroup": ["overall", "october", "nov_dec"]},
            color_discrete_sequence=[C["cyan"], C["emerald"], C["slate"]],
        )
        fig_mae.update_traces(textfont=dict(family="JetBrains Mono, monospace", size=10.5))
        fig_mae.update_layout(yaxis_title="MAE (minutes · lower is better)", xaxis_title="")
        style_fig(fig_mae, height=370, title="MAE Comparison by Subgroup", bottom_legend=True)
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
            color_discrete_sequence=[C["cyan"], C["emerald"], C["slate"]],
        )
        fig_rmse.update_traces(textfont=dict(family="JetBrains Mono, monospace", size=10.5))
        fig_rmse.update_layout(yaxis_title="RMSE (minutes · lower is better)", xaxis_title="")
        style_fig(fig_rmse, height=370, title="RMSE Comparison by Subgroup", bottom_legend=True)
        st.plotly_chart(fig_rmse, width="stretch", config=PLOT_CFG)

    st.dataframe(sub_reg, width="stretch", hide_index=True)

    sc_img = ASSETS_DIR / "scatter_actual_vs_predicted.png"
    er_img = ASSETS_DIR / "error_distribution.png"
    if sc_img.exists() and er_img.exists():
        st.markdown('<div class="sec-title">Original PySpark Diagnostic Plots (Member 7)</div>', unsafe_allow_html=True)
        st.markdown('<div class="sec-desc">Deterministic sample scatter (left) and Spark-aggregated error distribution across all 1.41M test flights (right).</div>', unsafe_allow_html=True)
        v1, v2 = st.columns(2)
        with v1:
            st.image(str(sc_img), width="stretch")
        with v2:
            st.image(str(er_img), width="stretch")

    st.markdown(
        """
        <div class="insight-box insight-compact">
        <b>Key Regression Takeaways:</b><br>
        • <b>Why RMSE (~34.8m) &gt;&gt; MAE (~14.6m):</b> 66.8% of eligible test flights have <code>delay_minutes = 0</code>, while extreme delays reach <code>1,638</code> min—heavily penalizing squared errors.<br>
        • <b>Clipping Negative Linear Predictions:</b> Linear Regression produced <code>15,408</code> negative raw predictions; clipping at <code>0</code> aligns predictions with the non-negative target.<br>
        • <b>October vs. Nov–Dec:</b> October shows lower error despite 100% <code>UNKNOWN</code> airports because October had milder real delays (12.44% late vs. 17.95% in Nov–Dec).
        </div>
        """,
        unsafe_allow_html=True,
    )

# =============================================================================
# TAB 6: EXECUTIVE SUMMARY & VIVA Q&A
# =============================================================================
with tab6:
    st.markdown('<div class="sec-title">3 Core Project Takeaways</div>', unsafe_allow_html=True)
    e1, e2, e3 = st.columns(3)
    with e1:
        st.markdown(
            """<div class="pipe-card">
            <span class="pipe-badge" style="background:rgba(34,211,238,0.14);color:#22D3EE;border:1px solid rgba(34,211,238,0.3);">01 · SCALE &amp; INTEGRITY</span>
            <h4>Zero Silent Data Loss</h4>
            <p>Processed all <b>5,819,079</b> flights (592.4 MB) in PySpark without Pandas conversion. Three broadcast LEFT joins preserved all <b>486,165</b> October numeric-ID flights transparently.</p>
            </div>""",
            unsafe_allow_html=True,
        )
    with e2:
        st.markdown(
            """<div class="pipe-card">
            <span class="pipe-badge" style="background:rgba(16,185,129,0.14);color:#34D399;border:1px solid rgba(16,185,129,0.3);">02 · ANALYTICS</span>
            <h4>Propagation Drives Delays</h4>
            <p>Delays surge <b>3.6×</b> from 05:00 AM (7.27%) to 20:00 PM (26.32%). Late Aircraft + Airline operations cause <b>72%</b> of delay minutes, while Weather drives <b>54.3%</b> of cancellations.</p>
            </div>""",
            unsafe_allow_html=True,
        )
    with e3:
        st.markdown(
            """<div class="pipe-card">
            <span class="pipe-badge" style="background:rgba(245,166,35,0.15);color:#FBBF24;border:1px solid rgba(245,166,35,0.35);">03 · ML HONESTY</span>
            <h4>Limits of Pre-Departure ML</h4>
            <p>Under strict chronological testing with zero leakage, schedules alone yield modest ranking signal (ROC-AUC 0.599) and R² ≈ 0—proving real-time weather/turnaround data is essential.</p>
            </div>""",
            unsafe_allow_html=True,
        )

    st.markdown('<div class="sec-title">Defense / Viva Quick Reference (Click to Expand)</div>', unsafe_allow_html=True)
    qas = [
        (
            "Why did Member 1 use 3 LEFT joins instead of INNER joins?",
            "Because October contains 486,165 flights with 5-digit BTS numeric airport IDs that do not exist in airports.csv. An INNER join would have silently deleted an entire month of real flights. LEFT joins keep all 5,819,079 rows and flag unmatched airports via ORIGIN_MATCHED / DEST_MATCHED.",
        ),
        (
            "Why is filling missing ARRIVAL_DELAY with 0 wrong?",
            "Zero means a flight arrived exactly on time. The 105,071 missing ARRIVAL_DELAY rows are cancelled or diverted flights—filling them with 0 would fabricate on-time arrivals and corrupt both descriptive metrics and ML labels.",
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
            "Exact arrival delay duration depends heavily on live weather, ATC holds, and inbound aircraft delays unknown before departure—so even in the lab's Spark ML example, linear R² can be slightly negative. Clipping Linear Regression's 15,408 negative predictions at 0 aligns them with the non-negative delay_minutes target.",
        ),
    ]
    for q, a in qas:
        with st.expander(f"❓ {q}"):
            st.write(a)
