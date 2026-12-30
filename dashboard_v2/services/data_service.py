
from pathlib import Path

import pandas as pd
import streamlit as st


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
PROCESSED_DATA = PROJECT_ROOT / "data" / "processed"


# Core datasets already created by the project
DATASETS = {
    "executive_metrics": "project_executive_summary_metrics.csv",
    "annual_trade": "india_annual_semiconductor_trade.csv",
    "trade_balance": "india_semiconductor_trade_balance.csv",
    "global_trade": "global_semiconductor_trade_balance_2025.csv",
    "supplier_dependency": "india_global_supplier_dependency_2025.csv",
    "product_risk": "india_product_risk_matrix_2025.csv",
    "disruption_exposure": "india_product_disruption_exposure_2025.csv",
}


@st.cache_data(show_spinner="Loading semiconductor intelligence data...")
def load_dataset(filename: str) -> pd.DataFrame:
    """Load one processed dataset."""
    file_path = PROCESSED_DATA / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {filename}")

    return pd.read_csv(file_path)


@st.cache_data(show_spinner="Preparing intelligence platform...")
def load_all_data() -> dict:
    """Load all core datasets."""
    return {
        key: load_dataset(filename)
        for key, filename in DATASETS.items()
    }


def get_executive_metric(data: dict, indicator: str) -> float:
    """Retrieve an executive metric by its exact indicator name."""
    metrics = data["executive_metrics"]

    result = metrics.loc[
        metrics["Executive Indicator"] == indicator,
        "Value",
    ]

    if result.empty:
        raise ValueError(f"Executive metric not found: {indicator}")

    return float(result.iloc[0])


def validate_core_data(data: dict) -> None:
    """Check essential columns before dashboard rendering."""

    required_columns = {
        "executive_metrics": {"Executive Indicator", "Value"},
        "annual_trade": {
            "period", "product_code", "trade_flow", "total_trade_billion"
        },
        "trade_balance": {
            "period", "product_code", "exports", "imports", "trade_balance"
        },
        "global_trade": {
            "economy", "exports_billion_usd", "imports_billion_usd"
        },
        "supplier_dependency": {
            "supplier", "import_value_billion_usd", "supplier_share_pct"
        },
        "product_risk": {
            "Product Category", "Imports (USD B)", "Supplier HHI"
        },
        "disruption_exposure": {
            "cmdCode", "largest_supplier", "exposed_imports_billion"
        },
    }

    for dataset_name, columns in required_columns.items():
        missing = columns.difference(data[dataset_name].columns)

        if missing:
            raise ValueError(
                f"{dataset_name} is missing columns: {sorted(missing)}"
            )
