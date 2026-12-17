import streamlit as st
from utils.common import apply_global_style

st.set_page_config(
    page_title="Birth & Death Rate Analysis",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_global_style()

pages = [
    st.Page("pages/1_Overview.py", title="Overview", icon="🏠", default=True),
    st.Page("pages/2_Country_Analysis.py", title="Country Analysis", icon="🌐"),
    st.Page("pages/3_Trends_Statistics.py", title="Trends & Statistics", icon="📈"),
    st.Page("pages/4_Demographics.py", title="Demographics", icon="👥"),
    st.Page("pages/5_About.py", title="About", icon="ℹ️"),
]
navigation = st.navigation(pages, position="sidebar")
navigation.run()
