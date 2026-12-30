
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from utils.data_loader import load_dashboard_data


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="THE SILICON MONOPOLY",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==========================================================
# DESIGN SYSTEM
# ==========================================================

def load_css():
    css_path = Path(__file__).parent / "assets" / "style.css"

    with open(css_path, "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True,
        )


load_css()


# ==========================================================
# LOAD DATA
# ==========================================================

try:
    data = load_dashboard_data()

except Exception as error:
    st.error(f"Unable to load dashboard data: {error}")
    st.stop()


# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def get_metric(metrics, indicator):
    """Retrieve a value from the executive metrics dataset."""

    result = metrics.loc[
        metrics["Executive Indicator"] == indicator,
        "Value",
    ]

    if result.empty:
        raise ValueError(f"Missing executive metric: {indicator}")

    return float(result.iloc[0])


def style_chart(fig, height=380):
    """Apply the chart theme while reserving space for title, legend and labels."""
    current_margin = fig.layout.margin
    left = max(current_margin.l or 0, 70)
    right = max(current_margin.r or 0, 45)
    top = max(current_margin.t or 0, 132)
    bottom = max(current_margin.b or 0, 78)

    fig.update_layout(
        template="plotly_dark",
        height=height,
        autosize=True,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Arial", color="#A1AABD", size=12),
        margin=dict(l=left, r=right, t=top, b=bottom),
        title=dict(
            font=dict(size=17, color="#E5E9F2"),
            x=0.02,
            xanchor="left",
            y=1.19,
            yanchor="top",
        ),
        legend=dict(
            orientation="h",
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#C5CCDA", size=10),
            yanchor="bottom",
            y=1.035,
            xanchor="left",
            x=0.02,
        ),
        hoverlabel=dict(
            bgcolor="#252D40",
            bordercolor="#514477",
            font=dict(color="#E5E9F2", family="Arial", size=12),
        ),
        colorway=["#9275F5", "#55C6D9", "#B3A2FF", "#F08091", "#A1AABD", "#8D9DE0"],
        uniformtext_minsize=9,
        uniformtext_mode="show",
    )
    fig.update_xaxes(
        gridcolor="#252D40",
        zerolinecolor="#39445B",
        linecolor="#39445B",
        tickfont=dict(color="#A1AABD"),
        title_font=dict(color="#C5CCDA"),
        automargin=True,
    )
    fig.update_yaxes(
        gridcolor="#252D40",
        zerolinecolor="#39445B",
        linecolor="#39445B",
        tickfont=dict(color="#A1AABD"),
        title_font=dict(color="#C5CCDA"),
        automargin=True,
    )
    # Outside bar labels should render beyond the bar without being clipped by the trace.
    fig.update_traces(cliponaxis=False, selector={"type": "bar"})
    return fig


def plotly_chart(fig, width="stretch"):
    """Show Plotly's native toolbar on hover; CSS places it in a separate top lane."""
    st.plotly_chart(
        fig,
        width=width,
        config={
            "displayModeBar": "hover",
            "displaylogo": False,
            "responsive": True,
            "modeBarButtonsToRemove": ["sendDataToCloud"],
        },
    )


def metric_row(items):
    """Render KPI metrics in spacious rows of three."""

    for start in range(0, len(items), 3):
        row_items = items[start:start + 3]
        columns = st.columns(len(row_items))

        for column, (label, value, help_text) in zip(
            columns, row_items
        ):
            with column:
                st.metric(
                    label=label,
                    value=value,
                    help=help_text,
                )


def format_billions(value):
    """Format a USD-billion value consistently."""
    return f"${float(value):,.2f}B"


# ==========================================================
# SIDEBAR
# ==========================================================

st.sidebar.title("◈ SILICON INTELLIGENCE")

st.sidebar.caption("GLOBAL SEMICONDUCTOR TRADE ANALYTICS")

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Executive Overview",
        "India Trade Analysis",
        "Global Benchmark",
        "Supplier Dependency",
        "Product Risk Analysis",
    ],
)


# Scroll only the main content container when navigation changes.
# No descendant scrollable elements (charts, tables, expanders) are touched.
previous_page = st.session_state.get("_previous_dashboard_page")
if previous_page != page:
    st.html(
        """<script>
        (() => {
          requestAnimationFrame(() => {
            const main = document.querySelector('[data-testid="stMain"]');
            const target = main && main.scrollHeight > main.clientHeight
              ? main
              : document.scrollingElement;
            if (target) target.scrollTo({ top: 0, left: 0, behavior: "instant" });
          });
        })();
        </script>""",
        unsafe_allow_javascript=True,
    )
    st.session_state["_previous_dashboard_page"] = page

st.sidebar.divider()

st.sidebar.markdown(
    """
    **DATA PERIOD**

    2010–2025

    **DATA SOURCE**

    UN Comtrade

    **PROJECT**

    THE SILICON MONOPOLY
    """
)


# ==========================================================
# MAIN HEADER
# ==========================================================

st.title("◈ THE SILICON MONOPOLY")

st.caption(
    "GLOBAL SEMICONDUCTOR INTELLIGENCE  |  "
    "INDIA'S IMPORT DEPENDENCY  |  2010–2025"
)

st.divider()


# ==========================================================
# EXECUTIVE OVERVIEW
# ==========================================================

if page == "Executive Overview":

    metrics = data["executive_metrics"]

    st.header("Executive Overview")

    st.caption(
        "INDIA'S SEMICONDUCTOR IMPORT EXPOSURE "
        "AND GLOBAL SUPPLIER CONCENTRATION"
    )

    # ------------------------------------------------------
    # KPI CARDS
    # ------------------------------------------------------

    imports = get_metric(
        metrics,
        "HS 8542 imports (USD B)",
    )

    processor_share = get_metric(
        metrics,
        "Processors/controllers import share (%)",
    )

    supplier_hhi = get_metric(
        metrics,
        "Overall supplier HHI",
    )

    top_five_share = get_metric(
        metrics,
        "Top five supplier share (%)",
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="HS 8542 IMPORTS",
            value=f"${imports:.2f}B",
            help="India's 2025 imports of electronic integrated circuits.",
        )

    with col2:
        st.metric(
            label="PROCESSOR IMPORT SHARE",
            value=f"{processor_share:.2f}%",
            help="Share of HS 8542 imports represented by processors and controllers.",
        )

    with col3:
        st.metric(
            label="SUPPLIER HHI",
            value=f"{supplier_hhi:,.0f}",
            help="Herfindahl-Hirschman Index of supplier concentration.",
        )

    with col4:
        st.metric(
            label="TOP FIVE SUPPLIERS",
            value=f"{top_five_share:.2f}%",
            help="Combined share of India's five largest HS 8542 suppliers.",
        )

    st.divider()

    # ------------------------------------------------------
    # HISTORICAL TRADE TREND
    # ------------------------------------------------------

    st.subheader("India | Historical Semiconductor Trade")

    st.caption(
        "Combined HS 8541 and HS 8542 imports and exports | USD billions"
    )

    annual = data["annual_trade"].copy()

    annual_summary = (
        annual.groupby(
            ["period", "trade_flow"],
            as_index=False,
        )["total_trade_billion"]
        .sum()
    )

    trade_fig = px.line(
        annual_summary,
        x="period",
        y="total_trade_billion",
        color="trade_flow",
        markers=True,
        color_discrete_map={
            "Import": "#55C6D9",
            "Export": "#9275F5",
        },
        labels={
            "period": "Year",
            "total_trade_billion": "Trade value (USD B)",
            "trade_flow": "Trade flow",
        },
        title="Semiconductor Import vs Export Trajectory",
    )

    trade_fig.update_traces(
        line=dict(width=3),
        marker=dict(size=7),
    )

    trade_fig.update_xaxes(
        dtick=1,
        tickangle=-45,
    )

    trade_fig = style_chart(trade_fig, height=430)

    plotly_chart(
        trade_fig,
        width="stretch",
    )

    st.divider()

    # ------------------------------------------------------
    # SUPPLIER CONCENTRATION
    # ------------------------------------------------------

    st.subheader("Global Supplier Dependency")

    st.caption(
        "India's HS 8542 import supplier distribution | 2025"
    )

    suppliers = data["supplier_dependency"].copy()

    suppliers = suppliers.sort_values(
        "supplier_share_pct",
        ascending=False,
    ).head(10)

    supplier_fig = px.bar(
        suppliers.sort_values(
            "supplier_share_pct",
            ascending=True,
        ),
        x="supplier_share_pct",
        y="supplier",
        orientation="h",
        text="supplier_share_pct",
        labels={
            "supplier": "Supplier economy",
            "supplier_share_pct": "Import share (%)",
        },
        title="Top 10 Semiconductor Import Suppliers",
        color="supplier_share_pct",
        color_continuous_scale=[
            "#252D40",
            "#55C6D9",
            "#9275F5",
        ],
    )

    supplier_fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside",
        cliponaxis=False,
    )

    supplier_fig.update_layout(
        coloraxis_showscale=False,
        xaxis_range=[
            0,
            suppliers["supplier_share_pct"].max() * 1.25,
        ],
    )

    supplier_fig = style_chart(
        supplier_fig,
        height=450,
    )

    plotly_chart(
        supplier_fig,
        width="stretch",
    )

    st.divider()

    
    # ------------------------------------------------------
    # PRODUCT RISK
    # ------------------------------------------------------

    st.subheader("Semiconductor Product Risk")

    st.caption(
        "Supplier concentration by semiconductor product category | 2025"
    )

    risk = data["product_risk"].copy()

    risk = risk.sort_values(
        "Risk Rank",
        ascending=True,
    )

    # Short labels for a cleaner chart
    product_labels = {
        854231: "Processors & controllers",
        854232: "Memory ICs",
        854233: "Amplifiers",
        854239: "Other integrated circuits",
        854290: "IC parts",
    }

    risk["Chart Label"] = risk["HS Code"].map(
        product_labels
    )

    risk_col1, risk_col2 = st.columns(
        [1.3, 1],
        gap="large",
    )

    with risk_col1:

        risk_fig = px.bar(
            risk.sort_values(
                "Supplier HHI",
                ascending=True,
            ),
            x="Supplier HHI",
            y="Chart Label",
            orientation="h",
            color="Concentration Tier",
            text="Supplier HHI",
            hover_data={
                "Product Category": True,
                "HS Code": True,
                "Supplier HHI": ":,.0f",
                "Chart Label": False,
            },
            color_discrete_map={
                "Very High": "#F08091",
                "High": "#9275F5",
                "Moderate": "#55C6D9",
            },
            title="Supplier Concentration by Product",
            labels={
                "Supplier HHI": "Supplier HHI",
                "Chart Label": "Product category",
            },
        )

        risk_fig.update_traces(
            textposition="outside",
            cliponaxis=False,
        )

        risk_fig.update_layout(
            yaxis_title=None,
            xaxis_title="Supplier HHI",
            legend_title="Risk tier",
        )

        risk_fig = style_chart(
            risk_fig,
            height=430,
        )

        plotly_chart(
            risk_fig,
            width="stretch",
        )

    with risk_col2:

        st.markdown("#### Highest-risk categories")

        for _, row in risk.head(3).iterrows():

            label = product_labels.get(
                int(row["HS Code"]),
                row["Product Category"],
            )

            st.markdown(
                f"""
                **{int(row['Risk Rank'])}. {label}**

                HS Code: `{int(row['HS Code'])}`

                HHI: `{row['Supplier HHI']:,.0f}`

                Largest supplier: **{row['Largest Supplier']}**

                Supplier share:
                **{row['Largest Supplier Share (%)']:.2f}%**
                """
            )

            st.divider()



# ==========================================================
# INDIA TRADE ANALYSIS
# ==========================================================


elif page == "India Trade Analysis":

    st.header("India Semiconductor Trade")

    st.caption(
        "HISTORICAL TRADE INTELLIGENCE | HS 8541 & HS 8542 | 2010–2025"
    )

    trade = data["trade_balance"].copy()

    product_names = {
        8541: "HS 8541 — Semiconductor devices",
        8542: "HS 8542 — Integrated circuits",
    }

    # ------------------------------------------------------
    # FILTERS
    # ------------------------------------------------------

    st.subheader("Analysis Controls")

    filter_col1, filter_col2 = st.columns(2)

    with filter_col1:
        selected_product = st.selectbox(
            "Select product category",
            ["Both products", *product_names.values()],
        )

    with filter_col2:
        selected_years = st.slider(
            "Select analysis period",
            min_value=2010,
            max_value=2025,
            value=(2010, 2025),
            step=1,
        )

    filtered = trade[
        trade["period"].between(
            selected_years[0],
            selected_years[1],
        )
    ].copy()

    if selected_product != "Both products":
        selected_code = {
            name: code
            for code, name in product_names.items()
        }[selected_product]

        filtered = filtered[
            filtered["product_code"] == selected_code
        ]

    filtered["Product"] = filtered["product_code"].map(
        product_names
    )

    # ------------------------------------------------------
    # AGGREGATE BY YEAR
    # ------------------------------------------------------

    annual = (
        filtered.groupby("period", as_index=False)
        .agg(
            exports=("exports", "sum"),
            imports=("imports", "sum"),
            trade_balance=("trade_balance", "sum"),
        )
    )

    annual["exports_billion"] = annual["exports"] / 1e9
    annual["imports_billion"] = annual["imports"] / 1e9
    annual["deficit_billion"] = (
        -annual["trade_balance"] / 1e9
    )

    # ------------------------------------------------------
    # LATEST SELECTED YEAR KPIs
    # ------------------------------------------------------

    latest = annual.iloc[-1]

    st.divider()

    st.subheader(
        f"Trade Snapshot | {int(latest['period'])}"
    )

    k1, k2, k3 = st.columns(3)

    with k1:
        st.metric(
            "TOTAL IMPORTS",
            f"${latest['imports_billion']:.2f}B",
        )

    with k2:
        st.metric(
            "TOTAL EXPORTS",
            f"${latest['exports_billion']:.2f}B",
        )

    with k3:
        st.metric(
            "TRADE DEFICIT",
            f"${latest['deficit_billion']:.2f}B",
        )

    st.divider()

    # ------------------------------------------------------
    # IMPORT VS EXPORT TREND
    # ------------------------------------------------------

    st.subheader("Import vs Export Trajectory")

    trade_long = annual.melt(
        id_vars="period",
        value_vars=[
            "imports_billion",
            "exports_billion",
        ],
        var_name="trade_flow",
        value_name="trade_value",
    )

    trade_long["trade_flow"] = trade_long[
        "trade_flow"
    ].map({
        "imports_billion": "Imports",
        "exports_billion": "Exports",
    })

    trend_fig = px.line(
        trade_long,
        x="period",
        y="trade_value",
        color="trade_flow",
        markers=True,
        color_discrete_map={
            "Imports": "#55C6D9",
            "Exports": "#9275F5",
        },
        labels={
            "period": "Year",
            "trade_value": "Trade value (USD B)",
            "trade_flow": "Trade flow",
        },
        title="India's Semiconductor Trade Over Time",
    )

    trend_fig.update_traces(
        line=dict(width=3),
        marker=dict(size=7),
    )

    trend_fig.update_xaxes(dtick=1)

    trend_fig = style_chart(
        trend_fig,
        height=430,
    )

    plotly_chart(
        trend_fig,
        width="stretch",
    )

    st.divider()

    # ------------------------------------------------------
    # TRADE DEFICIT
    # ------------------------------------------------------

    st.subheader("Trade Deficit Analysis")

    deficit_fig = px.bar(
        annual,
        x="period",
        y="deficit_billion",
        color="deficit_billion",
        color_continuous_scale=[
            "#55C6D9",
            "#9275F5",
            "#F08091",
        ],
        labels={
            "period": "Year",
            "deficit_billion": "Trade deficit (USD B)",
        },
        title="Annual Semiconductor Trade Deficit",
    )

    deficit_fig.update_layout(
        coloraxis_showscale=False,
    )

    deficit_fig = style_chart(
        deficit_fig,
        height=380,
    )

    plotly_chart(
        deficit_fig,
        width="stretch",
    )

    st.divider()

    # ------------------------------------------------------
    # PRODUCT COMPARISON TABLE
    # ------------------------------------------------------

    st.subheader(f"Product-Level Trade Comparison | {selected_years[0]}–{selected_years[1]}")

    product_summary = (
        filtered.groupby(
            ["product_code", "Product"],
            as_index=False,
        )
        .agg(
            exports=("exports", "sum"),
            imports=("imports", "sum"),
            trade_balance=("trade_balance", "sum"),
        )
    )

    product_summary["Exports (USD B)"] = (
        product_summary["exports"] / 1e9
    )

    product_summary["Imports (USD B)"] = (
        product_summary["imports"] / 1e9
    )

    product_summary["Deficit (USD B)"] = (
        -product_summary["trade_balance"] / 1e9
    )

    st.dataframe(
        product_summary[
            [
                "product_code",
                "Product",
                "Exports (USD B)",
                "Imports (USD B)",
                "Deficit (USD B)",
            ]
        ].rename(
            columns={"product_code": "HS Code"}
        ).round(3),
        width="stretch",
        hide_index=True,
    )



# ==========================================================
# GLOBAL BENCHMARK
# ==========================================================

elif page == "Global Benchmark":

    global_trade = data["global_trade"].copy()

    st.header("Global Semiconductor Trade Benchmark")
    st.caption("GLOBAL INTEGRATED CIRCUIT TRADE | HS 8542 | 2025")

    numeric_columns = [
        "exports_billion_usd",
        "imports_billion_usd",
        "net_trade_balance_billion_usd",
        "total_trade_billion_usd",
    ]
    for column in numeric_columns:
        global_trade[column] = pd.to_numeric(global_trade[column], errors="coerce")

    global_trade = global_trade.dropna(
        subset=["economy", *numeric_columns]
    ).copy()

    india_rows = global_trade[
        global_trade["reporterISO"].astype(str).str.upper() == "IND"
    ]
    if india_rows.empty:
        india_rows = global_trade[
            global_trade["economy"].astype(str).str.casefold() == "india"
        ]

    if india_rows.empty:
        st.error("India could not be identified in the global trade dataset. Check reporterISO and economy values.")
        st.stop()

    india = india_rows.iloc[0]
    total_economies = global_trade["economy"].nunique()
    india_rank = int(
        global_trade["imports_billion_usd"].rank(ascending=False, method="min").loc[india_rows.index].iloc[0]
    )

    st.subheader("India | Global Position")
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.metric("INDIA'S HS 8542 IMPORTS", f"${india['imports_billion_usd']:.2f}B")
    with k2:
        st.metric("INDIA'S HS 8542 EXPORTS", f"${india['exports_billion_usd']:.2f}B")
    with k3:
        st.metric("NET TRADE BALANCE", f"${india['net_trade_balance_billion_usd']:.2f}B")
    with k4:
        st.metric("IMPORT RANK", f"#{india_rank} of {total_economies}")

    st.divider()
    st.subheader("Global Import Landscape")
    st.caption("Largest reported HS 8542 import markets | 2025 | USD billions")

    top_n = st.slider(
        "Number of economies to display",
        min_value=5,
        max_value=min(30, total_economies),
        value=min(15, total_economies),
        step=1,
    )
    ranked = global_trade.nlargest(top_n, "imports_billion_usd").copy()
    if not (ranked["reporterISO"].astype(str).str.upper() == "IND").any():
        ranked = pd.concat([ranked, india_rows], ignore_index=True)
        ranked = ranked.drop_duplicates(subset=["reporterISO"])
    ranked = ranked.sort_values("imports_billion_usd", ascending=True)
    ranked["Highlight"] = ranked["reporterISO"].astype(str).str.upper().map(
        lambda value: "India" if value == "IND" else "Other economies"
    )

    import_fig = px.bar(
        ranked,
        x="imports_billion_usd",
        y="economy",
        orientation="h",
        color="Highlight",
        color_discrete_map={"India": "#F08091", "Other economies": "#55C6D9"},
        text="imports_billion_usd",
        labels={"imports_billion_usd": "Imports (USD B)", "economy": "Economy"},
        title="Largest Integrated Circuit Import Markets",
        hover_data={
            "exports_billion_usd": ":,.2f",
            "net_trade_balance_billion_usd": ":,.2f",
        },
    )
    import_fig.update_traces(texttemplate="$%{text:,.1f}B", textposition="outside", cliponaxis=False)
    import_fig.update_layout(
        legend_title_text="",
        xaxis_range=[0, ranked["imports_billion_usd"].max() * 1.22],
    )
    import_fig = style_chart(import_fig, max(420, 28 * len(ranked) + 100))
    plotly_chart(import_fig, width="stretch")

    st.divider()
    st.subheader("Import vs Export Powerhouses")
    st.caption("Compare trade scale and direction across selected economies.")

    preferred = [
        "China", "Hong Kong SAR", "Singapore", "Malaysia",
        "Korea", "United States", "India", "Japan", "Taiwan",
    ]
    available_names = global_trade["economy"].astype(str).unique().tolist()
    defaults = [name for name in preferred if name in available_names]
    selected_countries = st.multiselect(
        "Select economies to compare",
        options=sorted(available_names),
        default=defaults[:7],
    )

    if selected_countries:
        comparison = global_trade[
            global_trade["economy"].astype(str).isin(selected_countries)
        ].copy()
        comparison_long = comparison.melt(
            id_vars=["economy", "reporterISO"],
            value_vars=["imports_billion_usd", "exports_billion_usd"],
            var_name="trade_flow",
            value_name="trade_value",
        )
        comparison_long["trade_flow"] = comparison_long["trade_flow"].map({
            "imports_billion_usd": "Imports",
            "exports_billion_usd": "Exports",
        })
        comparison_fig = px.bar(
            comparison_long,
            x="economy",
            y="trade_value",
            color="trade_flow",
            barmode="group",
            color_discrete_map={"Imports": "#55C6D9", "Exports": "#9275F5"},
            labels={
                "economy": "Economy",
                "trade_value": "Trade value (USD B)",
                "trade_flow": "Trade flow",
            },
            title="Imports and Exports by Selected Economy",
        )
        comparison_fig.update_layout(xaxis_tickangle=-30)
        plotly_chart(style_chart(comparison_fig, 440), width="stretch")
    else:
        st.info("Select at least one economy to display the comparison.")

    st.divider()
    st.subheader("Global Trade Position")
    st.caption(
        "Net trade balance = exports minus imports. The two panels isolate "
        "the economies with the largest net import and export positions."
    )

    # Separate importers and exporters so the full 115-economy chart
    # does not compress the bars and labels into an unreadable view.
    position_data = global_trade.copy()
    position_data["Trade position"] = position_data[
        "net_trade_balance_billion_usd"
    ].apply(lambda value: "Net exporter" if value >= 0 else "Net importer")

    chart_limit = st.slider(
        "Economies per trade-position chart",
        min_value=5,
        max_value=20,
        value=12,
        step=1,
        key="global_position_limit",
    )

    importers = position_data[
        position_data["net_trade_balance_billion_usd"] < 0
    ].nsmallest(chart_limit, "net_trade_balance_billion_usd").copy()
    exporters = position_data[
        position_data["net_trade_balance_billion_usd"] > 0
    ].nlargest(chart_limit, "net_trade_balance_billion_usd").copy()

    # Mark India explicitly in the importer chart.
    importers["Highlight"] = importers["reporterISO"].astype(str).str.upper().map(
        lambda code: "India" if code == "IND" else "Other economies"
    )
    importers = importers.sort_values(
        "net_trade_balance_billion_usd", ascending=True
    )
    exporters = exporters.sort_values(
        "net_trade_balance_billion_usd", ascending=True
    )

    position_col1, position_col2 = st.columns(2, gap="large")

    with position_col1:
        st.markdown("#### Largest net importers")
        if not importers.empty:
            importer_fig = px.bar(
                importers,
                x="net_trade_balance_billion_usd",
                y="economy",
                orientation="h",
                color="Highlight",
                color_discrete_map={
                    "India": "#F08091",
                    "Other economies": "#55C6D9",
                },
                labels={
                    "net_trade_balance_billion_usd": "Net balance (USD B)",
                    "economy": "Economy",
                    "Highlight": "Economy",
                },
                hover_data={
                    "imports_billion_usd": ":,.2f",
                    "exports_billion_usd": ":,.2f",
                },
                title="Most negative net trade balances",
            )
            importer_fig.update_layout(legend_title_text="")
            plotly_chart(
                style_chart(importer_fig, max(460, 38 * len(importers) + 110)),
                width="stretch",
            )
        else:
            st.info("No net importers are present in this dataset.")

    with position_col2:
        st.markdown("#### Largest net exporters")
        if not exporters.empty:
            exporter_fig = px.bar(
                exporters,
                x="net_trade_balance_billion_usd",
                y="economy",
                orientation="h",
                color_discrete_sequence=["#8D9DE0"],
                labels={
                    "net_trade_balance_billion_usd": "Net balance (USD B)",
                    "economy": "Economy",
                },
                hover_data={
                    "imports_billion_usd": ":,.2f",
                    "exports_billion_usd": ":,.2f",
                },
                title="Most positive net trade balances",
            )
            plotly_chart(
                style_chart(exporter_fig, max(460, 38 * len(exporters) + 110)),
                width="stretch",
            )
        else:
            st.info("No net exporters are present in this dataset.")

    st.divider()
    st.subheader("Economy-Level Data Explorer")
    search_text = st.text_input(
        "Search an economy", placeholder="Type a country or economy name..."
    )
    table_data = global_trade.copy()
    if search_text.strip():
        table_data = table_data[
            table_data["economy"].astype(str).str.contains(
                search_text.strip(), case=False, na=False
            )
        ]
    table_data = table_data.sort_values("imports_billion_usd", ascending=False)
    st.dataframe(
        table_data[[
            "economy",
            "exports_billion_usd",
            "imports_billion_usd",
            "net_trade_balance_billion_usd",
            "total_trade_billion_usd",
            "trade_position",
        ]].rename(columns={
            "economy": "Economy",
            "exports_billion_usd": "Exports (USD B)",
            "imports_billion_usd": "Imports (USD B)",
            "net_trade_balance_billion_usd": "Net balance (USD B)",
            "total_trade_billion_usd": "Total trade (USD B)",
            "trade_position": "Trade position",
        }).round(3),
        width="stretch",
        hide_index=True,
    )
    st.caption(
        "Coverage and rankings reflect the economies present in the supplied 2025 dataset; "
        "they are not necessarily a complete ranking of all global semiconductor activity."
    )


# ==========================================================
# SUPPLIER DEPENDENCY
# ==========================================================

elif page == "Supplier Dependency":

    suppliers = data["supplier_dependency"].copy()
    disruption = data["disruption_exposure"].copy()
    executive_metrics = data["executive_metrics"]

    st.header("Supplier Dependency Intelligence")
    st.caption(
        "INDIA'S HS 8542 IMPORT NETWORK | SUPPLIER CONCENTRATION "
        "AND SINGLE-SUPPLIER DISRUPTION EXPOSURE | 2025"
    )

    # Standardize the core fields used throughout this page.
    suppliers["supplier_share_pct"] = pd.to_numeric(
        suppliers["supplier_share_pct"], errors="coerce"
    )
    suppliers["import_value_billion_usd"] = pd.to_numeric(
        suppliers["import_value_billion_usd"], errors="coerce"
    )
    suppliers = suppliers.dropna(
        subset=["supplier", "supplier_share_pct", "import_value_billion_usd"]
    ).copy()
    suppliers = suppliers.sort_values(
        "supplier_share_pct", ascending=False
    ).reset_index(drop=True)

    if suppliers.empty:
        st.error("The supplier dependency dataset contains no usable supplier rows.")
        st.stop()

    suppliers["supplier_rank"] = range(1, len(suppliers) + 1)
    suppliers["cumulative_share_pct"] = suppliers["supplier_share_pct"].cumsum()

    total_imports = suppliers["import_value_billion_usd"].sum()
    top_three_share = suppliers.head(3)["supplier_share_pct"].sum()
    top_five_share = get_metric(
        executive_metrics, "Top five supplier share (%)"
    )
    overall_hhi = get_metric(
        executive_metrics, "Overall supplier HHI"
    )
    effective_supplier_count = (
        10000 / overall_hhi if overall_hhi > 0 else float("nan")
    )

    st.subheader("Concentration Snapshot")
    metric_row([
        ("SUPPLIER ECONOMIES", f"{len(suppliers):,}",
         "Number of supplier rows in the processed 2025 dataset."),
        ("TOP THREE SHARE", f"{top_three_share:.2f}%",
         "Combined share of the three largest suppliers."),
        ("TOP FIVE SHARE", f"{top_five_share:.2f}%",
         "Source metric: combined share of India's five largest suppliers."),
        ("SUPPLIER HHI", f"{overall_hhi:,.0f}",
         "Herfindahl-Hirschman Index; higher values indicate greater concentration."),
        ("EFFECTIVE SUPPLIERS", f"{effective_supplier_count:.2f}",
         "Reciprocal-HHI equivalent (10,000 / HHI), a concentration indicator rather than a literal supplier count."),
    ])

    st.divider()
    st.subheader("Who Supplies India's Semiconductor Imports?")
    st.caption(
        "HS 8542 supplier distribution | Import value and share | 2025"
    )

    top_n = st.slider(
        "Suppliers to display",
        min_value=5,
        max_value=min(25, len(suppliers)),
        value=min(12, len(suppliers)),
        step=1,
        key="supplier_top_n",
    )

    top_suppliers = suppliers.head(top_n).copy().sort_values(
        "supplier_share_pct", ascending=True
    )

    supplier_fig = px.bar(
        top_suppliers,
        x="supplier_share_pct",
        y="supplier",
        orientation="h",
        color="supplier_share_pct",
        color_continuous_scale=["#252D40", "#55C6D9", "#9275F5"],
        text="supplier_share_pct",
        hover_data={
            "import_value_billion_usd": ":,.3f",
            "supplier_share_pct": ":.2f",
        },
        labels={
            "supplier": "Supplier economy",
            "supplier_share_pct": "Share of imports (%)",
            "import_value_billion_usd": "Import value (USD B)",
        },
        title=f"Top {top_n} Semiconductor Import Suppliers",
    )
    supplier_fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside",
        cliponaxis=False,
    )
    supplier_fig.update_layout(
        coloraxis_showscale=False,
        xaxis_range=[0, max(1, top_suppliers["supplier_share_pct"].max() * 1.25)],
        yaxis_title=None,
    )
    plotly_chart(
        style_chart(supplier_fig, max(420, 30 * top_n + 100)),
        width="stretch",
    )

    st.divider()
    concentration_col, profile_col = st.columns([1.15, 1], gap="large")

    with concentration_col:
        st.subheader("Cumulative Supplier Concentration")
        st.caption(
            "How quickly import dependence accumulates across ranked suppliers."
        )
        concentration_fig = px.area(
            suppliers,
            x="supplier_rank",
            y="cumulative_share_pct",
            markers=True,
            labels={
                "supplier_rank": "Supplier rank",
                "cumulative_share_pct": "Cumulative import share (%)",
            },
            title="Cumulative Share by Supplier Rank",
        )
        concentration_fig.update_traces(
            line=dict(color="#55C6D9", width=3),
            fillcolor="rgba(85,198,217,0.18)",
        )
        concentration_fig.update_yaxes(range=[0, 105], ticksuffix="%")
        concentration_fig.update_xaxes(dtick=10)
        plotly_chart(
            style_chart(concentration_fig, 390),
            width="stretch",
        )

    with profile_col:
        st.subheader("Supplier Profile")
        st.caption("Inspect an individual supplier's contribution.")
        selected_supplier = st.selectbox(
            "Choose a supplier",
            options=suppliers["supplier"].astype(str).tolist(),
            index=0,
            key="supplier_profile_select",
        )
        selected_row = suppliers[
            suppliers["supplier"].astype(str) == selected_supplier
        ].iloc[0]

        st.metric(
            "IMPORT VALUE",
            format_billions(selected_row["import_value_billion_usd"]),
        )
        st.metric(
            "SHARE OF INDIA'S HS 8542 IMPORTS",
            f"{selected_row['supplier_share_pct']:.2f}%",
        )
        st.metric(
            "SUPPLIER RANK",
            f"#{int(selected_row['supplier_rank'])}",
        )

        st.progress(
            min(max(float(selected_row["supplier_share_pct"]) / 100, 0), 1),
            text="Share of total HS 8542 imports",
        )

    st.divider()
    st.subheader("Supplier-Level Data Explorer")

    supplier_search = st.text_input(
        "Search supplier economy",
        placeholder="Type a supplier name...",
        key="supplier_search",
    )
    supplier_table = suppliers.copy()
    if supplier_search.strip():
        supplier_table = supplier_table[
            supplier_table["supplier"].astype(str).str.contains(
                supplier_search.strip(), case=False, na=False
            )
        ]

    st.dataframe(
        supplier_table[
            [
                "supplier_rank",
                "supplier",
                "import_value_billion_usd",
                "supplier_share_pct",
                "cumulative_share_pct",
            ]
        ].rename(columns={
            "supplier_rank": "Rank",
            "supplier": "Supplier",
            "import_value_billion_usd": "Imports (USD B)",
            "supplier_share_pct": "Import share (%)",
            "cumulative_share_pct": "Cumulative share (%)",
        }).round(3),
        width="stretch",
        hide_index=True,
    )

    st.divider()
    st.subheader("Single-Largest-Supplier Disruption Exposure")
    st.caption(
        "Illustrative concentration scenario: exposure if the largest supplier "
        "for each product category were disrupted. This is a sensitivity "
        "scenario, not a forecast or probability estimate."
    )

    disruption_columns = {
        "cmdCode",
        "cmdDesc",
        "largest_supplier",
        "largest_supplier_share_pct",
        "exposed_imports_billion",
        "remaining_trade_billion",
        "remaining_share_pct",
    }
    if disruption_columns.issubset(disruption.columns):

        disruption_view = disruption.copy()
        for column in [
            "largest_supplier_share_pct",
            "exposed_imports_billion",
            "remaining_trade_billion",
            "remaining_share_pct",
        ]:
            disruption_view[column] = pd.to_numeric(
                disruption_view[column], errors="coerce"
            )

        disruption_view = disruption_view.dropna(
            subset=["largest_supplier_share_pct", "exposed_imports_billion"]
        ).sort_values("exposed_imports_billion", ascending=True)

        
        # Short labels keep the chart readable without losing
        # the original product descriptions in the source data.
        product_labels = {
            854231: "Processors & controllers",
            854232: "Memory ICs",
            854233: "Amplifiers",
            854239: "Other integrated circuits",
            854290: "IC parts",
        }

        short_labels = pd.to_numeric(
            disruption_view["cmdCode"], errors="coerce"
        ).map(product_labels)
        disruption_view["chart_label"] = short_labels.fillna(
            disruption_view["cmdDesc"].astype(str).str.slice(0, 30)
        )

        exposure_fig = px.bar(
            disruption_view,
            x="exposed_imports_billion",
            y="chart_label",
            orientation="h",
            text="exposed_imports_billion",
            color_discrete_sequence=["#55C6D9"],
            hover_data={
                "cmdDesc": True,
                "largest_supplier": True,
                "largest_supplier_share_pct": ":.2f",
                "remaining_trade_billion": ":.3f",
                "chart_label": False,
            },
            labels={
                "chart_label": "Product category",
                "cmdDesc": "Full product description",
                "exposed_imports_billion": "Exposed imports (USD B)",
                "largest_supplier": "Largest supplier",
                "largest_supplier_share_pct": "Largest supplier share (%)",
                "remaining_trade_billion": "Remaining trade (USD B)",
            },
            title="Import Value Exposed by Product",
        )

        exposure_fig.update_traces(
            texttemplate="$%{text:.2f}B",
            textposition="outside",
            cliponaxis=False,
            marker_line_width=0,
        )

        exposure_fig.update_layout(
            showlegend=False,
            xaxis_range=[
                0,
                max(
                    0.1,
                    disruption_view["exposed_imports_billion"].max() * 1.25,
                ),
            ],
            yaxis_title=None,
            coloraxis_showscale=False,
            margin=dict(l=225, r=120, t=100, b=75),
            bargap=0.32,
        )

        plotly_chart(
            style_chart(
                exposure_fig,
                max(420, 65 * len(disruption_view) + 100),
            ),
            width="stretch",
        )


        st.dataframe(
            disruption_view[
                [
                    "cmdDesc",
                    "largest_supplier",
                    "largest_supplier_share_pct",
                    "exposed_imports_billion",
                    "remaining_trade_billion",
                    "remaining_share_pct",
                ]
            ].rename(columns={
                "cmdDesc": "Product category",
                "largest_supplier": "Largest supplier",
                "largest_supplier_share_pct": "Largest supplier share (%)",
                "exposed_imports_billion": "Exposed imports (USD B)",
                "remaining_trade_billion": "Remaining trade (USD B)",
                "remaining_share_pct": "Remaining share (%)",
            }).round(3),
            width="stretch",
            hide_index=True,
        )
    else:
        st.warning(
            "The disruption dataset is missing one or more expected fields. "
            "The supplier concentration analysis above is still available."
        )

    st.caption(
        "Source: processed UN Comtrade project datasets. Supplier shares and "
        "concentration metrics describe the supplied 2025 HS 8542 data."
    )


# ==========================================================
# PRODUCT RISK ANALYSIS
# ==========================================================

elif page == "Product Risk Analysis":

    risk = data["product_risk"].copy()
    disruption = data["disruption_exposure"].copy()

    st.header("Product Risk Intelligence")
    st.caption(
        "INDIA'S HS 8542 PRODUCT EXPOSURE | SUPPLIER CONCENTRATION "
        "AND SINGLE-SUPPLIER DISRUPTION SCENARIOS | 2025"
    )

    # Normalize numeric fields without changing the source datasets.
    risk_numeric = [
        "Risk Rank",
        "HS Code",
        "Imports (USD B)",
        "Supplier HHI",
        "Effective Suppliers",
        "Largest Supplier Share (%)",
        "Top 3 Share (%)",
    ]
    for column in risk_numeric:
        if column in risk.columns:
            risk[column] = pd.to_numeric(risk[column], errors="coerce")

    required_risk = [
        "Risk Rank", "HS Code", "Product Category", "Imports (USD B)",
        "Supplier HHI", "Effective Suppliers", "Largest Supplier",
        "Largest Supplier Share (%)", "Top 3 Share (%)", "Concentration Tier",
    ]
    missing_risk = [column for column in required_risk if column not in risk.columns]

    if missing_risk:
        st.error(
            "The product risk dataset is missing required fields: "
            + ", ".join(missing_risk)
        )
        st.stop()

    risk = risk.dropna(
        subset=["Risk Rank", "HS Code", "Imports (USD B)", "Supplier HHI"]
    ).sort_values("Risk Rank").copy()

    if risk.empty:
        st.error("No usable product risk records were found.")
        st.stop()

    short_names = {
        854231: "Processors & controllers",
        854232: "Memory ICs",
        854233: "Amplifiers",
        854239: "Other integrated circuits",
        854290: "IC parts",
    }
    risk["Short Product"] = risk["HS Code"].astype(int).map(short_names).fillna(
        risk["Product Category"].astype(str)
    )

    # ------------------------------------------------------
    # PORTFOLIO RISK SNAPSHOT
    # ------------------------------------------------------

    st.subheader("Portfolio Risk Snapshot")

    highest_hhi = risk.loc[risk["Supplier HHI"].idxmax()]
    highest_exposure = risk.loc[risk["Imports (USD B)"].idxmax()]
    highest_supplier_share = risk.loc[
        risk["Largest Supplier Share (%)"].idxmax()
    ]

    k1, k2, k3 = st.columns(3)
    with k1:
        st.metric(
            "PRODUCT CATEGORIES",
            f"{len(risk):,}",
            help="Number of HS 8542 product categories in the risk matrix.",
        )
    with k2:
        st.metric(
            "HIGHEST SUPPLIER HHI",
            f"{highest_hhi['Supplier HHI']:,.0f}",
            help=f"{highest_hhi['Short Product']} has the highest supplier concentration.",
        )
    with k3:
        st.metric(
            "LARGEST IMPORT CATEGORY",
            format_billions(highest_exposure["Imports (USD B)"]),
            help=f"{highest_exposure['Short Product']} has the largest import value.",
        )

    st.divider()

    # ------------------------------------------------------
    # RISK RANKING
    # ------------------------------------------------------

    st.subheader("Product-Level Supplier Concentration")
    st.caption(
        "Products ranked by the supplied risk matrix. HHI measures supplier "
        "concentration; higher values indicate a more concentrated supplier base."
    )

    risk_chart = risk.sort_values("Supplier HHI", ascending=True)
    risk_fig = px.bar(
        risk_chart,
        x="Supplier HHI",
        y="Short Product",
        orientation="h",
        color="Concentration Tier",
        text="Supplier HHI",
        color_discrete_map={
            "Very High": "#F08091",
            "High": "#9275F5",
            "Moderate": "#55C6D9",
            "Low": "#8D9DE0",
        },
        hover_data={
            "Product Category": True,
            "HS Code": True,
            "Imports (USD B)": ":,.2f",
            "Largest Supplier": True,
            "Largest Supplier Share (%)": ":.2f",
            "Top 3 Share (%)": ":.2f",
            "Supplier HHI": ":,.0f",
            "Short Product": False,
        },
        labels={
            "Supplier HHI": "Supplier HHI",
            "Short Product": "Product category",
            "Concentration Tier": "Concentration tier",
        },
        title="Supplier HHI by Semiconductor Product",
    )
    risk_fig.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="outside",
        cliponaxis=False,
    )
    risk_fig.update_layout(
        xaxis_range=[0, max(100, risk["Supplier HHI"].max() * 1.18)],
        yaxis_title=None,
        legend_title_text="",
    )
    plotly_chart(
        style_chart(risk_fig, max(390, 68 * len(risk) + 100)),
        width="stretch",
    )

    st.divider()

    # ------------------------------------------------------
    # CONCENTRATION DIMENSIONS
    # ------------------------------------------------------

    st.subheader("How Concentrated Is Each Product?")
    concentration_long = risk.melt(
        id_vars=["Short Product"],
        value_vars=["Largest Supplier Share (%)", "Top 3 Share (%)"],
        var_name="Concentration measure",
        value_name="Import share (%)",
    )
    concentration_long["Concentration measure"] = (
        concentration_long["Concentration measure"].replace({
            "Largest Supplier Share (%)": "Largest supplier",
            "Top 3 Share (%)": "Top three suppliers",
        })
    )

    concentration_fig = px.bar(
        concentration_long,
        x="Short Product",
        y="Import share (%)",
        color="Concentration measure",
        barmode="group",
        text="Import share (%)",
        color_discrete_map={
            "Largest supplier": "#9275F5",
            "Top three suppliers": "#55C6D9",
        },
        labels={
            "Short Product": "Product category",
            "Import share (%)": "Share of product imports (%)",
            "Concentration measure": "Measure",
        },
        title="Largest Supplier vs Top Three Supplier Share",
    )
    concentration_fig.update_traces(
        texttemplate="%{text:.1f}%",
        textposition="outside",
        cliponaxis=False,
    )
    concentration_fig.update_layout(
        yaxis_range=[0, 112],
        xaxis_tickangle=-20,
        legend_title_text="",
    )
    plotly_chart(
        style_chart(concentration_fig, 440),
        width="stretch",
    )

    st.divider()

    # ------------------------------------------------------
    # INTERACTIVE PRODUCT EXPLORER
    # ------------------------------------------------------

    st.subheader("Product Risk Explorer")
    st.caption("Select a product category to inspect its import and supplier profile.")

    selected_code = st.selectbox(
        "Choose a semiconductor product",
        options=risk["HS Code"].astype(int).tolist(),
        format_func=lambda code: (
            f"HS {code} — "
            f"{short_names.get(code, risk.loc[risk['HS Code'].eq(code), 'Product Category'].iloc[0])}"
        ),
        key="product_risk_select",
    )
    selected = risk.loc[risk["HS Code"].eq(selected_code)].iloc[0]

    st.markdown(f"### {selected['Short Product']}")
    st.caption(f"HS {int(selected['HS Code'])} | {selected['Product Category']}")

    p1, p2, p3, p4 = st.columns(4)
    with p1:
        st.metric("IMPORT VALUE", format_billions(selected["Imports (USD B)"]))
    with p2:
        st.metric("SUPPLIER HHI", f"{selected['Supplier HHI']:,.0f}")
    with p3:
        st.metric(
            "LARGEST SUPPLIER SHARE",
            f"{selected['Largest Supplier Share (%)']:.2f}%",
        )
    with p4:
        st.metric(
            "EFFECTIVE SUPPLIERS",
            f"{selected['Effective Suppliers']:.2f}",
        )

    tier = str(selected["Concentration Tier"])
    tier_colors = {
        "Very High": "#F08091",
        "High": "#9275F5",
        "Moderate": "#55C6D9",
        "Low": "#8D9DE0",
    }
    st.markdown(
        f"**Concentration tier:** "
        f"<span style='color:{tier_colors.get(tier, '#A1AABD')};font-weight:700'>"
        f"{tier}</span>",
        unsafe_allow_html=True,
    )
    st.markdown(f"**Largest supplier:** {selected['Largest Supplier']}")
    st.progress(
        min(max(float(selected["Largest Supplier Share (%)"]) / 100, 0), 1),
        text="Import share supplied by the largest supplier",
    )
    st.progress(
        min(max(float(selected["Top 3 Share (%)"]) / 100, 0), 1),
        text="Import share supplied by the three largest suppliers",
    )

    st.divider()

    # ------------------------------------------------------
    # DISRUPTION EXPOSURE SCENARIO
    # ------------------------------------------------------

    st.subheader("Single-Largest-Supplier Disruption Scenario")
    st.caption(
        "Illustrative sensitivity analysis: the import value associated with "
        "each product's largest supplier. This is not a forecast or probability estimate."
    )

    disruption_required = [
        "cmdCode", "cmdDesc", "largest_supplier",
        "largest_supplier_share_pct", "exposed_imports_billion",
        "remaining_trade_billion", "remaining_share_pct",
    ]

    if set(disruption_required).issubset(disruption.columns):
        disruption_view = disruption.copy()
        for column in [
            "largest_supplier_share_pct",
            "exposed_imports_billion",
            "remaining_trade_billion",
            "remaining_share_pct",
        ]:
            disruption_view[column] = pd.to_numeric(
                disruption_view[column], errors="coerce"
            )

        disruption_view["cmdCode"] = pd.to_numeric(
            disruption_view["cmdCode"], errors="coerce"
        )
        selected_disruption = disruption_view[
            disruption_view["cmdCode"].eq(selected_code)
        ]

        if not selected_disruption.empty:
            scenario = selected_disruption.iloc[0]
            s1, s2, s3 = st.columns(3)
            with s1:
                st.metric(
                    "EXPOSED IMPORT VALUE",
                    format_billions(scenario["exposed_imports_billion"]),
                )
            with s2:
                st.metric(
                    "SUPPLIER AT EXPOSURE",
                    str(scenario["largest_supplier"]),
                )
            with s3:
                st.metric(
                    "REMAINING TRADE",
                    format_billions(scenario["remaining_trade_billion"]),
                )

        chart_data = disruption_view.dropna(
            subset=["exposed_imports_billion", "largest_supplier_share_pct"]
        ).sort_values("exposed_imports_billion", ascending=True).copy()
        chart_data["Short Product"] = chart_data["cmdCode"].astype(int).map(
            short_names
        ).fillna(chart_data["cmdDesc"].astype(str).str.slice(0, 30))

        exposure_fig = px.bar(
            chart_data,
            x="exposed_imports_billion",
            y="Short Product",
            orientation="h",
            color="largest_supplier_share_pct",
            text="exposed_imports_billion",
            color_continuous_scale=["#55C6D9", "#9275F5", "#F08091"],
            hover_data={
                "largest_supplier": True,
                "largest_supplier_share_pct": ":.2f",
                "remaining_trade_billion": ":,.3f",
            },
            labels={
                "Short Product": "Product category",
                "exposed_imports_billion": "Exposed imports (USD B)",
                "largest_supplier_share_pct": "Largest supplier share (%)",
                "largest_supplier": "Largest supplier",
                "remaining_trade_billion": "Remaining trade (USD B)",
            },
            title="Import Value Exposed by Product",
        )
        exposure_fig.update_traces(
            texttemplate="$%{text:.2f}B",
            textposition="outside",
            cliponaxis=False,
        )
        exposure_fig.update_layout(
            coloraxis_colorbar_title="Supplier share (%)",
            xaxis_range=[
                0,
                max(0.1, chart_data["exposed_imports_billion"].max() * 1.3),
            ],
            yaxis_title=None,
            margin=dict(l=225, r=125, t=100, b=75),
            bargap=0.32,
        )
        plotly_chart(
            style_chart(exposure_fig, max(430, 75 * len(chart_data) + 110)),
            width="stretch",
        )

        st.dataframe(
            chart_data[[
                "cmdCode", "cmdDesc", "largest_supplier",
                "largest_supplier_share_pct", "exposed_imports_billion",
                "remaining_trade_billion", "remaining_share_pct",
            ]].rename(columns={
                "cmdCode": "HS Code",
                "cmdDesc": "Product category",
                "largest_supplier": "Largest supplier",
                "largest_supplier_share_pct": "Largest supplier share (%)",
                "exposed_imports_billion": "Exposed imports (USD B)",
                "remaining_trade_billion": "Remaining trade (USD B)",
                "remaining_share_pct": "Remaining share (%)",
            }).round(3),
            width="stretch",
            hide_index=True,
        )
    else:
        st.warning(
            "The disruption dataset is missing expected fields. "
            "Product concentration analysis remains available."
        )

    # ------------------------------------------------------
    # FULL PRODUCT RISK MATRIX
    # ------------------------------------------------------

    st.divider()
    st.subheader("Complete Product Risk Matrix")

    st.dataframe(
        risk[[
            "Risk Rank", "HS Code", "Short Product", "Imports (USD B)",
            "Supplier HHI", "Effective Suppliers", "Largest Supplier",
            "Largest Supplier Share (%)", "Top 3 Share (%)", "Concentration Tier",
        ]].rename(columns={
            "Risk Rank": "Risk rank",
            "HS Code": "HS code",
            "Short Product": "Product",
            "Imports (USD B)": "Imports (USD B)",
            "Supplier HHI": "Supplier HHI",
            "Effective Suppliers": "Effective suppliers",
            "Largest Supplier": "Largest supplier",
            "Largest Supplier Share (%)": "Largest supplier share (%)",
            "Top 3 Share (%)": "Top 3 share (%)",
            "Concentration Tier": "Risk tier",
        }).round(2),
        width="stretch",
        hide_index=True,
    )

    st.caption(
        "Source: processed UN Comtrade project datasets. HHI and supplier-share "
        "metrics describe the supplied 2025 HS 8542 product-level data."
    )


# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.caption(
    "THE SILICON MONOPOLY  |  "
    "GLOBAL SEMICONDUCTOR INTELLIGENCE  |  "
    "DATA: UN COMTRADE"
)
