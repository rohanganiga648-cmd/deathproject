import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_loader import load_data

NAVY = "#172554"
BLUE = "#3478E5"
PINK = "#EC6B9A"
PURPLE = "#6546C7"
GREEN = "#159A72"

def apply_global_style():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    html, body, [class*="css"] { font-family: Inter, sans-serif; }
    .stApp { background: #f4f6ff; }
    [data-testid="stSidebar"] { background: linear-gradient(180deg,#172554 0%,#1e3268 100%); }
    [data-testid="stSidebar"] * { color: #f8faff !important; }
    [data-testid="stMetric"] { background: white; padding: 17px 18px; border-radius: 16px;
      border: 1px solid #e8eafa; box-shadow: 0 3px 12px rgba(37,48,100,.06); }
    div[data-testid="stVerticalBlockBorderWrapper"] { border-radius: 16px; }
    h1, h2, h3 { color: #111b48; }
    .small-muted { color: #64748b; font-size: .88rem; }
    </style>
    """, unsafe_allow_html=True)

def get_data():
    try:
        return load_data()
    except Exception as exc:
        st.error(f"Could not load the dataset: {exc}")
        st.info("Check that the CSV file is saved in the project's data/ folder.")
        st.stop()

def sidebar_filters(df: pd.DataFrame, key_prefix="global"):
    st.sidebar.markdown("## 🌍 Birth & Death")
    st.sidebar.caption("Population analytics dashboard")
    countries = ["All countries"] + sorted(df["location"].dropna().unique().tolist())
    selected_country = st.sidebar.selectbox("Country / Area", countries, key=f"{key_prefix}_country")
    years = sorted(df["year"].dropna().unique().tolist())
    if len(years) > 1:
        year_range = st.sidebar.select_slider(
            "Year range", options=years, value=(years[0], years[-1]), key=f"{key_prefix}_years"
        )
    else:
        year_range = (years[0], years[0])
    filtered = df[df["year"].between(year_range[0], year_range[1])]
    if selected_country != "All countries":
        filtered = filtered[filtered["location"] == selected_country]
    st.sidebar.markdown("---")
    st.sidebar.caption(f"Showing {len(filtered):,} records")
    return filtered, selected_country, year_range

def fmt_number(value):
    if pd.isna(value):
        return "—"
    value = float(value)
    if abs(value) >= 1e9:
        return f"{value/1e9:.2f}B"
    if abs(value) >= 1e6:
        return f"{value/1e6:.2f}M"
    if abs(value) >= 1e3:
        return f"{value:,.0f}"
    return f"{value:,.1f}"

def chart_layout(fig, height=340):
    fig.update_layout(
        height=height, margin=dict(l=12, r=12, t=48, b=12),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="white",
        font=dict(family="Inter, sans-serif", color="#243052"),
        legend=dict(orientation="h", y=1.12, x=0),
        hoverlabel=dict(bgcolor="white"),
    )
    fig.update_xaxes(showgrid=False, linecolor="#e6e9f3")
    fig.update_yaxes(gridcolor="#edf0f7", zerolinecolor="#e6e9f3")
    return fig

def page_header(title, subtitle):
    st.title(title)
    st.caption(subtitle)

def metric_row(items):
    cols = st.columns(len(items))
    for col, (label, value, delta) in zip(cols, items):
        col.metric(label, value, delta)
