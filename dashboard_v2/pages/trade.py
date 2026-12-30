
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


PRODUCTS = {
    "Both semiconductor categories": None,
    "Semiconductor devices (HS 8541)": 8541,
    "Integrated circuits (HS 8542)": 8542,
}


def format_billion(value):
    return f"${value:,.2f}B"


def render_trade(data):

    # ======================================================
    # PAGE HEADER
    # ======================================================

    st.markdown(
        '<div class="section-eyebrow">INDIA · SEMICONDUCTOR TRADE</div>',
        unsafe_allow_html=True,
    )

    st.title("India's Trade Story")

    st.write(
        "Are India's semiconductor imports growing faster than its exports? "
        "Explore the trade trajectory, export performance and growing trade gap."
    )

    # ======================================================
    # PREPARE DATA
    # ======================================================

    trade = data["trade_balance"].copy()

    trade["period"] = pd.to_numeric(trade["period"])
    trade["product_code"] = pd.to_numeric(trade["product_code"])

    for column in ["imports", "exports", "trade_deficit_billion"]:
        trade[column] = pd.to_numeric(trade[column], errors="coerce")

    trade["imports_billion"] = trade["imports"] / 1e9
    trade["exports_billion"] = trade["exports"] / 1e9

    years = sorted(trade["period"].dropna().unique().astype(int))

    latest_year = max(years)

    # ======================================================
    # FILTERS
    # ======================================================

    st.markdown("### Explore trade data")

    filter_col1, filter_col2 = st.columns([1, 2])

    with filter_col1:
        selected_product = st.selectbox(
            "Semiconductor category",
            list(PRODUCTS.keys()),
            key="trade_product_filter",
        )

    with filter_col2:
        selected_years = st.slider(
            "Analysis period",
            min_value=min(years),
            max_value=max(years),
            value=(min(years), max(years)),
            key="trade_year_filter",
        )

    product_code = PRODUCTS[selected_product]

    filtered = trade[
        trade["period"].between(
            selected_years[0],
            selected_years[1],
        )
    ].copy()

    if product_code is not None:
        filtered = filtered[
            filtered["product_code"] == product_code
        ]

    if filtered.empty:
        st.warning("No trade data available for this selection.")
        return

    # Aggregate categories when both are selected.
    annual = (
        filtered.groupby("period", as_index=False)
        .agg(
            imports=("imports_billion", "sum"),
            exports=("exports_billion", "sum"),
            deficit=("trade_deficit_billion", "sum"),
        )
        .sort_values("period")
    )

    latest = annual.iloc[-1]

    # Previous year within the selected period.
    previous = annual.iloc[-2] if len(annual) >= 2 else None

    import_growth = None
    export_growth = None

    if previous is not None:
        if previous["imports"] != 0:
            import_growth = (
                (latest["imports"] - previous["imports"])
                / previous["imports"]
            ) * 100

        if previous["exports"] != 0:
            export_growth = (
                (latest["exports"] - previous["exports"])
                / previous["exports"]
            ) * 100

    # ======================================================
    # KPI CARDS
    # ======================================================

    st.markdown("---")
    st.markdown(
        f"### India's semiconductor trade in {int(latest['period'])}"
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total imports",
        format_billion(latest["imports"]),
        help="Total value of semiconductor imports in USD billions.",
    )

    c2.metric(
        "Total exports",
        format_billion(latest["exports"]),
        help="Total value of semiconductor exports in USD billions.",
    )

    c3.metric(
        "Trade deficit",
        format_billion(latest["deficit"]),
        help="Imports minus exports. A positive figure represents a trade deficit.",
    )

    c4.metric(
        "Import growth",
        f"{import_growth:+.1f}%" if import_growth is not None else "N/A",
        help="Year-on-year import growth compared with the previous available year.",
    )

    if previous is not None:
        st.caption(
            f"Growth compares {int(latest['period'])} "
            f"with {int(previous['period'])}."
        )

    # ======================================================
    # IMPORT TREND
    # ======================================================

    st.markdown("---")
    st.markdown("## 01 · The import trajectory")

    st.write(
        "How has India's semiconductor import requirement evolved over time?"
    )

    fig_import = px.area(
        annual,
        x="period",
        y="imports",
        markers=True,
        labels={
            "period": "Year",
            "imports": "Imports (USD billions)",
        },
    )

    fig_import.update_traces(
        line=dict(color="#55C7D5", width=3),
        fillcolor="rgba(85, 199, 213, 0.13)",
        marker=dict(size=7),
        hovertemplate="Year: %{x}<br>Imports: $%{y:.2f}B<extra></extra>",
    )

    fig_import.update_layout(
        template="plotly_dark",
        height=420,
        margin=dict(l=15, r=20, t=25, b=15),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        hovermode="x unified",
    )

    fig_import.update_xaxes(
        dtick=2,
        showgrid=False,
    )

    fig_import.update_yaxes(
        gridcolor="rgba(255,255,255,0.09)",
        zeroline=False,
    )

    st.plotly_chart(fig_import, width="stretch")

    # ======================================================
    # EXPORT TREND
    # ======================================================

    st.markdown("## 02 · India's export performance")

    st.write(
        "Exports are shown separately so their smaller values remain visible "
        "without being compressed by the much larger import figures."
    )

    fig_export = px.line(
        annual,
        x="period",
        y="exports",
        markers=True,
        labels={
            "period": "Year",
            "exports": "Exports (USD billions)",
        },
    )

    fig_export.update_traces(
        line=dict(color="#A78BFA", width=3),
        marker=dict(size=8),
        hovertemplate="Year: %{x}<br>Exports: $%{y:.3f}B<extra></extra>",
    )

    fig_export.update_layout(
        template="plotly_dark",
        height=360,
        margin=dict(l=15, r=20, t=25, b=15),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        hovermode="x unified",
    )

    fig_export.update_xaxes(
        dtick=2,
        showgrid=False,
    )

    fig_export.update_yaxes(
        gridcolor="rgba(255,255,255,0.09)",
        zeroline=False,
    )

    st.plotly_chart(fig_export, width="stretch")

    # ======================================================
    # TRADE DEFICIT
    # ======================================================

    st.markdown("---")
    st.markdown("## 03 · The widening trade gap")

    st.write(
        "The trade deficit represents the difference between India's "
        "semiconductor imports and exports."
    )

    fig_deficit = go.Figure()

    fig_deficit.add_trace(
        go.Bar(
            x=annual["period"],
            y=annual["deficit"],
            marker_color="#E58A76",
            name="Trade deficit",
            hovertemplate=(
                "Year: %{x}<br>"
                "Trade deficit: $%{y:.2f}B"
                "<extra></extra>"
            ),
        )
    )

    fig_deficit.update_layout(
        template="plotly_dark",
        height=380,
        xaxis_title="Year",
        yaxis_title="Trade deficit (USD billions)",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=15, r=20, t=25, b=15),
        showlegend=False,
    )

    fig_deficit.update_xaxes(
        dtick=2,
        showgrid=False,
    )

    fig_deficit.update_yaxes(
        gridcolor="rgba(255,255,255,0.09)",
    )

    st.plotly_chart(fig_deficit, width="stretch")

    # ======================================================
    # PRODUCT COMPARISON
    # ======================================================

    st.markdown("---")
    st.markdown("## 04 · Two industries, two trade positions")

    st.write(
        "Compare semiconductor devices (HS 8541) with integrated circuits "
        "(HS 8542) in the latest available year."
    )

    comparison = trade[
    trade["period"] == int(latest["period"])
    ].copy()
    comparison["product"] = comparison["product_code"].map({
        8541: "Semiconductor devices · HS 8541",
        8542: "Integrated circuits · HS 8542",
    })

    comparison = (
        comparison.groupby("product", as_index=False)
        .agg(
            imports=("imports_billion", "sum"),
            exports=("exports_billion", "sum"),
            deficit=("trade_deficit_billion", "sum"),
        )
    )

    comparison_long = comparison.melt(
        id_vars="product",
        value_vars=["imports", "exports"],
        var_name="trade_flow",
        value_name="value",
    )

    comparison_long["trade_flow"] = (
        comparison_long["trade_flow"].str.title()
    )

    fig_comparison = px.bar(
        comparison_long,
        x="product",
        y="value",
        color="trade_flow",
        barmode="group",
        color_discrete_map={
            "Imports": "#55C7D5",
            "Exports": "#A78BFA",
        },
        labels={
            "product": "Product category",
            "value": "Trade value (USD billions)",
            "trade_flow": "Trade direction",
        },
        text_auto=".2f",
    )

    fig_comparison.update_layout(
    template="plotly_dark",
    height=420,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=15, r=15, t=65, b=15),
    legend_title_text="",
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="center",
        x=0.5,
    ),
)

    fig_comparison.update_yaxes(
        gridcolor="rgba(255,255,255,0.09)",
    )

    st.plotly_chart(fig_comparison, width="stretch")

    # ======================================================
    # ANALYTICAL INSIGHTS
    # ======================================================

    st.markdown("---")
    st.markdown("## 05 · Trade intelligence")

    if len(annual) >= 2:

        import_difference = latest["imports"] - previous["imports"]
        export_difference = latest["exports"] - previous["exports"]
        deficit_difference = latest["deficit"] - previous["deficit"]

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### Import movement")

            direction = (
                "increased"
                if import_difference > 0
                else "decreased"
                if import_difference < 0
                else "remained unchanged"
            )

            st.write(
                f"India's semiconductor imports {direction} by "
                f"**{format_billion(abs(import_difference))}** "
                f"between {int(previous['period'])} and "
                f"{int(latest['period'])}."
            )

        with col2:
            st.markdown("### Export movement")

            direction = (
                "increased"
                if export_difference > 0
                else "decreased"
                if export_difference < 0
                else "remained unchanged"
            )

            st.write(
                f"Exports {direction} by "
                f"**{format_billion(abs(export_difference))}** "
                f"over the same period."
            )

        if deficit_difference > 0:
            st.info(
                f"The trade deficit widened by "
                f"**{format_billion(deficit_difference)}** "
                f"compared with the previous available year."
            )
        elif deficit_difference < 0:
            st.success(
                f"The trade deficit narrowed by "
                f"**{format_billion(abs(deficit_difference))}** "
                f"compared with the previous available year."
            )
        else:
            st.info("The trade deficit remained unchanged.")

    else:
        st.info(
            "Select a longer analysis period to generate year-on-year insights."
        )

    # ======================================================
    # DATA TABLE
    # ======================================================

    with st.expander("Explore the underlying annual trade data"):

        display_data = annual.rename(
            columns={
                "period": "Year",
                "imports": "Imports (USD B)",
                "exports": "Exports (USD B)",
                "deficit": "Trade deficit (USD B)",
            }
        )

        st.dataframe(
            display_data.round(3),
            width="stretch",
            hide_index=True,
        )

    # ======================================================
    # SOURCE NOTE
    # ======================================================

    st.markdown("---")

    st.caption(
        "Source: Project processed datasets · "
        "Trade values shown in USD billions · "
        "HS 8541: Semiconductor devices · "
        "HS 8542: Electronic integrated circuits."
    )
