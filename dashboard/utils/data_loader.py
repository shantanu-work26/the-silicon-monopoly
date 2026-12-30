from pathlib import Path

import pandas as pd
import streamlit as st


# Project root: THE_SILICON_MONOPOLY/
PROJECT_ROOT = Path(__file__).resolve().parents[2]
PROCESSED_DATA = PROJECT_ROOT / "data" / "processed"


@st.cache_data
def load_csv(filename: str) -> pd.DataFrame:
    """Load a processed CSV dataset."""

    file_path = PROCESSED_DATA / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    return pd.read_csv(file_path)


@st.cache_data
def load_dashboard_data() -> dict:
    """Load all core datasets required by the dashboard."""

    return {
        "executive_metrics": load_csv(
            "project_executive_summary_metrics.csv"
        ),

        "annual_trade": load_csv(
            "india_annual_semiconductor_trade.csv"
        ),

        "trade_balance": load_csv(
            "india_semiconductor_trade_balance.csv"
        ),

        "global_trade": load_csv(
            "global_semiconductor_trade_balance_2025.csv"
        ),

        "supplier_dependency": load_csv(
            "india_global_supplier_dependency_2025.csv"
        ),

        "product_risk": load_csv(
            "india_product_risk_matrix_2025.csv"
        ),

        "disruption_exposure": load_csv(
            "india_product_disruption_exposure_2025.csv"
        ),
    }