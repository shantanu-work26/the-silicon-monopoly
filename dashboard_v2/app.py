
from pathlib import Path
from pages.trade import render_trade
from pages.overview import render_overview
from pages.global_benchmark import render_global
from pages.suppliers import render_suppliers
from pages.product_risk import render_product_risk

import streamlit as st

from services.data_service import (
    load_all_data,
    get_executive_metric,
    validate_core_data,
)


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="THE SILICON MONOPOLY",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ==========================================================
# DESIGN SYSTEM
# ==========================================================

CSS_PATH = Path(__file__).parent / "assets" / "style.css"

if CSS_PATH.exists():
    st.html(f"<style>{CSS_PATH.read_text(encoding='utf-8')}</style>")


# ==========================================================
# LOAD DATA
# ==========================================================

try:
    data = load_all_data()
    validate_core_data(data)

except Exception as error:
    st.error(f"Unable to load project data: {error}")
    st.stop()


# ==========================================================
# NAVIGATION STATE
# ==========================================================

PAGES = ["Overview", "Trade", "Global", "Suppliers", "Risk"]

if "active_page" not in st.session_state:
    st.session_state.active_page = "Overview"


def go_home():
    st.session_state.active_page = "Overview"


# ==========================================================
# BRAND HEADER — CLICK TO RETURN HOME
# ==========================================================

st.button(
    "◈  THE SILICON MONOPOLY     TRADE INTELLIGENCE",
    key="home_brand",
    on_click=go_home,
    type="tertiary",
)


# ==========================================================
# TOP NAVIGATION
# ==========================================================

selected_page = st.radio(
    "Main navigation",
    PAGES,
    key="active_page",
    horizontal=True,
    label_visibility="collapsed",
)


# ==========================================================
# OVERVIEW
# ==========================================================

if selected_page == "Overview":
    render_overview(data)


# ==========================================================
# TRADE
# ==========================================================

elif selected_page == "Trade":
    render_trade(data)


# ==========================================================
# GLOBAL
# ==========================================================

elif selected_page == "Global":
    render_global(data)


# ==========================================================
# SUPPLIERS
# ==========================================================

elif selected_page == "Suppliers":
    render_suppliers(data)


# ==========================================================
# RISK
# ==========================================================

elif selected_page == "Risk":
    render_product_risk(data)
