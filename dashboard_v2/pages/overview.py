
import streamlit as st
import pandas as pd
import plotly.express as px


def render_overview(data):

    # ------------------------------------------------------
    # PAGE INTRODUCTION
    # ------------------------------------------------------

    st.markdown(
        """
        <section class="hero">
            <div class="eyebrow">SEMICONDUCTOR TRADE INTELLIGENCE · INDIA</div>
            <h1>
                The world runs on chips.<br>
                <span>Where does India stand?</span>
            </h1>
            <p>
                Understand India's semiconductor imports,
                export performance and dependence on global suppliers.
            </p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    # ------------------------------------------------------
    # DATA PREPARATION
    # ------------------------------------------------------

    annual = data["annual_trade"].copy()
    balance = data["trade_balance"].copy()
    suppliers = data["supplier_dependency"].copy()
    executive = data["executive_metrics"].copy()

    annual["period"] = pd.to_numeric(annual["period"])
    balance["period"] = pd.to_numeric(balance["period"])

    available_years = sorted(
        annual["period"].dropna().unique().astype(int).tolist()
    )

    latest_year = max(available_years)

    # ------------------------------------------------------
    # FILTERS
    # ------------------------------------------------------

    st.markdown("### Explore the data")

    filter_col1, filter_col2 = st.columns([1, 3])

    with filter_col1:
        selected_year = st.selectbox(
            "Select year",
            available_years,
            index=available_years.index(latest_year),
        )

    with filter_col2:
        product_choice = st.selectbox(
            "Semiconductor category",
            ["Integrated circuits (HS 8542)", "Semiconductor devices (HS 8541)"],
        )

    product_code = (
        8542 if product_choice.startswith("Integrated") else 8541
    )

    # ------------------------------------------------------
    # SELECTED YEAR METRICS
    # ------------------------------------------------------

    selected_balance = balance[
        (balance["period"] == selected_year)
        & (balance["product_code"] == product_code)
    ]

    if selected_balance.empty:
        st.warning("No trade balance data is available for this selection.")
        return

    row = selected_balance.iloc[0]

    imports = float(row["imports"]) / 1e9
    exports = float(row["exports"]) / 1e9
    deficit = float(row["trade_deficit_billion"])

    # Executive metrics
    processor_share = float(
        executive.loc[
            executive["Executive Indicator"]
            == "Processors/controllers import share (%)",
            "Value",
        ].iloc[0]
    )

    # Supplier concentration is available for HS 8542 in 2025.
    top_five_share = (
        suppliers["supplier_share_pct"].nlargest(5).sum()
    )

    # ------------------------------------------------------
    # KPI CARDS
    # ------------------------------------------------------

    st.markdown("### India's semiconductor trade at a glance")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total imports",
            f"${imports:,.2f}B",
            help="Total import value for the selected product and year.",
        )

    with col2:
        st.metric(
            "Total exports",
            f"${exports:,.2f}B",
            help="Total export value for the selected product and year.",
        )

    with col3:
        st.metric(
            "Import-export gap",
            f"${deficit:,.2f}B",
            help="How much more India imported than it exported.",
        )

    st.caption(
        f"Selected year: {selected_year} · "
        f"Category: {product_choice}"
    )

    # ------------------------------------------------------
    # PLAIN LANGUAGE INSIGHT
    # ------------------------------------------------------

    st.markdown(
        f"""
        <section class="insight">
            <div class="eyebrow">WHAT THIS MEANS</div>
            <p>
                In {selected_year}, India imported
                <strong>${imports:,.2f} billion</strong> worth of
                {product_choice.lower()} and exported
                <strong>${exports:,.2f} billion</strong>.
                The difference was
                <strong>${deficit:,.2f} billion</strong>.
            </p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    # ------------------------------------------------------
    # HISTORICAL TRADE TREND
    # ------------------------------------------------------

    st.markdown("### How has India's trade changed over time?")

    trend = annual[
        annual["product_code"] == product_code
    ].copy()

    trend = trend[
        trend["trade_flow"].isin(["Import", "Export"])
    ]

    fig = px.line(
        trend,
        x="period",
        y="total_trade_billion",
        color="trade_flow",
        markers=True,
        labels={
            "period": "Year",
            "total_trade_billion": "Trade value (USD billions)",
            "trade_flow": "Trade direction",
        },
        color_discrete_map={
            "Import": "#55C6D9",
            "Export": "#A78BFA",
        },
    )

    fig.update_layout(
        template="plotly_dark",
        height=420,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=30, b=20),
        legend=dict(
            orientation="h",
            y=1.12,
            x=0,
        ),
        hovermode="x unified",
    )

    fig.update_xaxes(
        showgrid=False,
        dtick=2,
    )

    fig.update_yaxes(
        gridcolor="#26394D",
        zeroline=False,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar": "hover", "responsive": True},
    )

    # ------------------------------------------------------
    # SUPPLIER DEPENDENCY
    # ------------------------------------------------------

    st.markdown("### Who supplies India's integrated circuits?")

    st.caption(
        "Supplier breakdown is based on the 2025 HS 8542 dataset."
    )

    supplier_view = (
        suppliers.groupby("supplier", as_index=False)
        .agg(
            import_value=("import_value_billion_usd", "sum"),
            share=("supplier_share_pct", "sum"),
        )
        .sort_values("import_value", ascending=False)
        .head(8)
    )

    supplier_col1, supplier_col2 = st.columns([3, 2])

    with supplier_col1:

        supplier_fig = px.bar(
            supplier_view.sort_values(
                "import_value", ascending=True
            ),
            x="import_value",
            y="supplier",
            orientation="h",
            text="share",
            labels={
                "import_value": "Import value (USD billions)",
                "supplier": "Supplier",
                "share": "Import share (%)",
            },
            color="share",
            color_continuous_scale=["#21445B", "#55C6D9"],
        )

        supplier_fig.update_traces(
            texttemplate="%{text:.1f}%",
            textposition="outside",
            cliponaxis=False,
        )

        supplier_fig.update_layout(
            template="plotly_dark",
            height=390,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=10, r=65, t=20, b=20),
            coloraxis_showscale=False,
        )

        st.plotly_chart(
            supplier_fig,
            use_container_width=True,
            config={"displayModeBar": "hover", "responsive": True},
        )

    with supplier_col2:

        st.metric(
            "Top five supplier share",
            f"{top_five_share:.2f}%",
        )

        st.metric(
            "Processor/controller share",
            f"{processor_share:.2f}%",
        )

        st.markdown(
            """
            **In simple terms**

            A high supplier share means India relies heavily
            on a relatively small group of international
            sources for its integrated circuits.
            """
        )

    # ------------------------------------------------------
    # FOOTNOTE
    # ------------------------------------------------------

    st.divider()

    st.caption(
        "Source: Project processed datasets · "
        "Trade values shown in USD billions · "
        "Supplier indicators refer to 2025 HS 8542 imports."
    )
