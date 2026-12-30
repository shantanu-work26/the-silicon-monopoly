
import pandas as pd
import plotly.express as px
import streamlit as st


def render_product_risk(data):

    risk = data["product_risk"].copy()
    exposure = data["disruption_exposure"].copy()

    st.markdown(
        '<p class="eyebrow">PRODUCT RISK INTELLIGENCE · INDIA</p>',
        unsafe_allow_html=True,
    )

    st.title("Where Is India's Chip Supply Most Vulnerable?")

    st.write(
        "Explore product-level supplier concentration, "
        "import dependency and potential supply-chain exposure."
    )

    st.caption("2025 · HS 8542 · Values in USD billions")

    st.divider()

    # --------------------------------------------------
    # 01 — RISK OVERVIEW
    # --------------------------------------------------

    st.header("01 · The product risk landscape")

    risk["Imports (USD B)"] = pd.to_numeric(
        risk["Imports (USD B)"], errors="coerce"
    )

    risk["Supplier HHI"] = pd.to_numeric(
        risk["Supplier HHI"], errors="coerce"
    )

    risk["Largest Supplier Share (%)"] = pd.to_numeric(
        risk["Largest Supplier Share (%)"], errors="coerce"
    )

    risk = risk.dropna(
        subset=["Imports (USD B)", "Supplier HHI"]
    ).copy()

    total_imports = risk["Imports (USD B)"].sum()

    highest_hhi = risk.loc[risk["Supplier HHI"].idxmax()]
    highest_share = risk.loc[
        risk["Largest Supplier Share (%)"].idxmax()
    ]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Product categories",
        len(risk),
    )

    c2.metric(
        "Highest supplier HHI",
        f"{highest_hhi['Supplier HHI']:,.0f}",
    )

    c3.metric(
        "Highest single-supplier share",
        f"{highest_share['Largest Supplier Share (%)']:.1f}%",
    )

    st.info(
        f"**Key finding:** {highest_hhi['Product Category']} "
        f"has the highest supplier concentration in the "
        f"2025 product-risk dataset."
    )

    st.divider()

    # --------------------------------------------------
    # 02 — SUPPLIER CONCENTRATION
    # --------------------------------------------------

    
    st.header("02 · Which products depend on fewer suppliers?")

    st.write(
        "A higher HHI indicates that imports are concentrated "
        "among fewer suppliers."
    )

    risk_chart = risk.sort_values(
        "Supplier HHI",
        ascending=True,
    ).copy()

    # Short labels for a cleaner chart
    risk_chart["Chart Category"] = (
        risk_chart["Product Category"]
        .str.replace(
            "Electronic integrated circuits; ",
            "",
            regex=False,
        )
        .str.replace(
            "processors and controllers, whether or not combined with memories, converters, logic circuits, amplifiers, clock and timing circuits, or other circuits",
            "Processors & controllers",
            regex=False,
        )
    )

    fig_hhi = px.bar(
        risk_chart,
        x="Supplier HHI",
        y="Chart Category",
        orientation="h",
        color="Supplier HHI",
        color_continuous_scale="Purples",
        hover_data={
            "Product Category": True,
            "Supplier HHI": ":.0f",
            "Largest Supplier": True,
            "Largest Supplier Share (%)": ":.1f",
            "Imports (USD B)": ":.2f",
            "Chart Category": False,
        },
        labels={
            "Supplier HHI": "Supplier concentration index (HHI)",
            "Chart Category": "Product category",
            "Product Category": "Full product category",
        },
    )

    fig_hhi.update_layout(
        height=480,
        margin=dict(l=25, r=35, t=30, b=50),
        coloraxis_showscale=False,
        yaxis=dict(
            automargin=True,
            tickfont=dict(size=12),
        ),
        xaxis=dict(
            rangemode="tozero",
            showgrid=True,
            gridcolor="rgba(150, 170, 200, 0.12)",
        ),
    )

    st.plotly_chart(fig_hhi, width="stretch")

    st.caption(
        "HHI is calculated from supplier market shares. "
        "Higher values indicate greater concentration."
    )

    st.divider()


    
    # --------------------------------------------------
    # 03 — SINGLE SUPPLIER DEPENDENCY
    # --------------------------------------------------

    st.header("03 · Who is the dominant supplier?")

    supplier_chart = risk.sort_values(
        "Largest Supplier Share (%)",
        ascending=True,
    ).copy()

    supplier_chart["Chart Category"] = (
        supplier_chart["Product Category"]
        .str.replace(
            "Electronic integrated circuits; ",
            "",
            regex=False,
        )
        .str.replace(
            "processors and controllers, whether or not combined with memories, converters, logic circuits, amplifiers, clock and timing circuits, or other circuits",
            "Processors & controllers",
            regex=False,
        )
    )

    fig_supplier = px.bar(
        supplier_chart,
        x="Largest Supplier Share (%)",
        y="Chart Category",
        orientation="h",
        color="Largest Supplier",
        hover_data={
            "Product Category": True,
            "Largest Supplier": True,
            "Largest Supplier Share (%)": ":.2f",
            "Imports (USD B)": ":.2f",
            "Chart Category": False,
        },
        labels={
            "Largest Supplier Share (%)": "Share of product imports (%)",
            "Chart Category": "Product category",
            "Product Category": "Full product category",
            "Largest Supplier": "Largest supplier",
        },
    )

    fig_supplier.update_layout(
        height=480,
        margin=dict(l=25, r=35, t=30, b=50),
        legend_title_text="Largest supplier",
        yaxis=dict(
            automargin=True,
            tickfont=dict(size=12),
        ),
        xaxis=dict(
            rangemode="tozero",
            range=[0, 100],
            showgrid=True,
            gridcolor="rgba(150, 170, 200, 0.12)",
        ),
    )

    st.plotly_chart(fig_supplier, width="stretch")

    st.divider()


    
    # --------------------------------------------------
    # 04 — DISRUPTION EXPOSURE
    # --------------------------------------------------

    st.header("04 · Where could supply disruptions matter?")

    st.write(
        "Compare product categories by the import value "
        "associated with concentrated supplier exposure."
    )

    exposure_chart = exposure.copy()

    exposure_chart["exposed_imports_billion"] = pd.to_numeric(
        exposure_chart["exposed_imports_billion"],
        errors="coerce",
    )

    exposure_chart = exposure_chart.dropna(
        subset=["exposed_imports_billion"]
    )

    exposure_chart["Chart Category"] = (
        exposure_chart["cmdDesc"]
        .str.replace(
            "Electronic integrated circuits; ",
            "",
            regex=False,
        )
        .str.replace(
            "processors and controllers, whether or not combined with memories, converters, logic circuits, amplifiers, clock and timing circuits, or other circuits",
            "Processors & controllers",
            regex=False,
        )
    )

    exposure_chart = exposure_chart.sort_values(
        "exposed_imports_billion",
        ascending=True,
    )

    fig_exposure = px.bar(
        exposure_chart,
        x="exposed_imports_billion",
        y="Chart Category",
        orientation="h",
        color="largest_supplier",
        hover_data={
            "cmdDesc": True,
            "largest_supplier": True,
            "exposed_imports_billion": ":.3f",
            "Chart Category": False,
        },
        labels={
            "exposed_imports_billion": "Exposed imports (USD billions)",
            "Chart Category": "Product category",
            "cmdDesc": "Full product category",
            "largest_supplier": "Largest supplier",
        },
    )

    fig_exposure.update_layout(
        height=480,
        margin=dict(l=25, r=35, t=55, b=50),
        legend_title_text="Largest supplier",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0,
        ),
        yaxis=dict(
            automargin=True,
            tickfont=dict(size=12),
        ),
        xaxis=dict(
            rangemode="tozero",
            showgrid=True,
            gridcolor="rgba(150, 170, 200, 0.12)",
        ),
    )

    st.plotly_chart(fig_exposure, width="stretch")

    st.info(
        "Exposure is a sensitivity measure based on supplier "
        "concentration. It does not represent a forecast, "
        "probability of disruption or predicted financial loss."
    )

    st.divider()


    # --------------------------------------------------
    # 05 — PRODUCT RISK DATA
    # --------------------------------------------------

    st.header("05 · Explore product risk data")

    display_columns = [
        "Risk Rank",
        "Product Category",
        "Imports (USD B)",
        "Supplier HHI",
        "Effective Suppliers",
        "Largest Supplier",
        "Largest Supplier Share (%)",
        "Top 3 Share (%)",
        "Concentration Tier",
    ]

    available_columns = [
        col for col in display_columns if col in risk.columns
    ]

    risk_table = (
        risk[available_columns]
        .sort_values("Risk Rank")
        .reset_index(drop=True)
    )
    risk_table["Product Category"] = risk_table[
        "Product Category"
    ].replace({
        "Electronic integrated circuits; processors and controllers, whether or not combined with memories, converters, logic circuits, amplifiers, clock and timing circuits, or other circuits":
        "Electronic integrated circuits; processors & controllers"
    })

    st.dataframe(
    risk_table.style.format({
        "Imports (USD B)": "{:.2f}",
        "Supplier HHI": "{:,.0f}",
        "Effective Suppliers": "{:.2f}",
        "Largest Supplier Share (%)": "{:.2f}%",
        "Top 3 Share (%)": "{:.2f}%",
    }),
    hide_index=True,
    width="stretch",
    )

    st.caption(
        "Source: Project processed datasets · UN Comtrade-derived data "
        "· 2025 · HS 8542 · Values in USD billions."
    )
