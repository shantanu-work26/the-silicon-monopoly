
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


def format_billion(value):
    return f"${value:,.2f}B"


def render_global(data):

    # ======================================================
    # PREPARE DATA
    # ======================================================

    df = data["global_trade"].copy()

    numeric_columns = [
        "exports_billion_usd",
        "imports_billion_usd",
        "net_trade_balance_billion_usd",
        "total_trade_billion_usd",
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(subset=["economy"] + numeric_columns)

    india = df.loc[df["reporterISO"] == "IND"]

    if india.empty:
        st.error("India is missing from the global trade dataset.")
        return

    india = india.iloc[0]

    # ======================================================
    # HEADER
    # ======================================================

    st.markdown(
        '<div class="section-eyebrow">GLOBAL · SEMICONDUCTOR TRADE</div>',
        unsafe_allow_html=True,
    )

    st.title("The Global Race")

    st.write(
        "Which economies dominate global integrated-circuit trade, "
        "and where does India stand in this competitive landscape?"
    )

    st.caption(
        "2025 global benchmark · HS 8542 · Values in USD billions"
    )

    # ======================================================
    # INDIA'S POSITION
    # ======================================================

    st.markdown("---")
    st.markdown("## India's position in the global market")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "India's imports",
        format_billion(india["imports_billion_usd"]),
    )

    c2.metric(
        "India's exports",
        format_billion(india["exports_billion_usd"]),
    )

    c3.metric(
        "Trade deficit",
        format_billion(abs(india["net_trade_balance_billion_usd"])),
    )

    c4.metric(
        "Total trade",
        format_billion(india["total_trade_billion_usd"]),
    )

    st.info(
        f"India imported {format_billion(india['imports_billion_usd'])} "
        f"of integrated circuits while exporting only "
        f"{format_billion(india['exports_billion_usd'])} in 2025. "
        "This makes India a net importer in the supplied benchmark."
    )

    # ======================================================
    # GLOBAL EXPORT RANKING
    # ======================================================

    st.markdown("---")
    st.markdown("## 01 · Who exports the most?")

    st.write(
        "Explore the leading economies by integrated-circuit export value."
    )

    top_exporters = (
        df.nlargest(10, "exports_billion_usd")
        .sort_values("exports_billion_usd", ascending=True)
    )

    fig_exports = px.bar(
        top_exporters,
        x="exports_billion_usd",
        y="economy",
        orientation="h",
        text="exports_billion_usd",
        labels={
            "exports_billion_usd": "Exports (USD billions)",
            "economy": "Economy",
        },
    )

    fig_exports.update_traces(
        marker_color="#55C7D5",
        texttemplate="$%{x:.1f}B",
        textposition="outside",
        cliponaxis=False,
        hovertemplate="%{y}<br>Exports: $%{x:.2f}B<extra></extra>",
    )

    fig_exports.update_layout(
        template="plotly_dark",
        height=480,
        margin=dict(l=15, r=100, t=25, b=15),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False,
    )

    fig_exports.update_xaxes(
        gridcolor="rgba(255,255,255,0.09)",
    )

    fig_exports.update_yaxes(
        showgrid=False,
    )

    st.plotly_chart(fig_exports, width="stretch")

    # ======================================================
    # GLOBAL IMPORT RANKING
    # ======================================================

    st.markdown("---")
    st.markdown("## 02 · Who imports the most?")

    st.write(
        "The largest import markets reveal where integrated circuits "
        "are being sourced in significant quantities."
    )

    top_importers = (
        df.nlargest(10, "imports_billion_usd")
        .sort_values("imports_billion_usd", ascending=True)
    )

    fig_imports = px.bar(
        top_importers,
        x="imports_billion_usd",
        y="economy",
        orientation="h",
        text="imports_billion_usd",
        labels={
            "imports_billion_usd": "Imports (USD billions)",
            "economy": "Economy",
        },
    )

    fig_imports.update_traces(
        marker_color="#A78BFA",
        texttemplate="$%{x:.1f}B",
        textposition="outside",
        cliponaxis=False,
        hovertemplate="%{y}<br>Imports: $%{x:.2f}B<extra></extra>",
    )

    fig_imports.update_layout(
        template="plotly_dark",
        height=480,
        margin=dict(l=15, r=100, t=25, b=15),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False,
    )

    fig_imports.update_xaxes(
        gridcolor="rgba(255,255,255,0.09)",
    )

    fig_imports.update_yaxes(
        showgrid=False,
    )

    st.plotly_chart(fig_imports, width="stretch")

    # ======================================================
    # NET TRADE POSITION
    # ======================================================

    st.markdown("---")
    st.markdown("## 03 · Exporters versus importers")

    st.write(
        "A positive trade balance means exports exceed imports. "
        "A negative balance means imports exceed exports."
    )

    top_export_surplus = df.nlargest(
        8,
        "net_trade_balance_billion_usd",
    )

    top_import_deficit = df.nsmallest(
        8,
        "net_trade_balance_billion_usd",
    )

    balance_data = pd.concat(
        [top_export_surplus, top_import_deficit]
    ).drop_duplicates(subset="reporterISO")

    balance_data = balance_data.sort_values(
        "net_trade_balance_billion_usd"
    )

    fig_balance = px.bar(
        balance_data,
        x="net_trade_balance_billion_usd",
        y="economy",
        orientation="h",
        color="net_trade_balance_billion_usd",
        color_continuous_scale=[
            "#E58A76",
            "#263D58",
            "#55C7D5",
        ],
        labels={
            "net_trade_balance_billion_usd": "Net trade balance (USD billions)",
            "economy": "Economy",
        },
    )

    fig_balance.add_vline(
        x=0,
        line_color="white",
        line_width=1,
    )

    fig_balance.update_layout(
        template="plotly_dark",
        height=560,
        margin=dict(l=15, r=30, t=25, b=15),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        coloraxis_showscale=False,
    )

    fig_balance.update_xaxes(
        gridcolor="rgba(255,255,255,0.09)",
        zeroline=False,
    )

    fig_balance.update_yaxes(
        showgrid=False,
    )

    st.plotly_chart(fig_balance, width="stretch")

    # ======================================================
    # COUNTRY COMPARISON EXPLORER
    # ======================================================

    st.markdown("---")
    st.markdown("## 04 · Compare economies")

    st.write(
        "Select economies to compare their semiconductor import, export "
        "and trade-balance positions."
    )

    preferred = [
        "India",
        "China",
        "USA",
        "Japan",
        "Rep. of Korea",
        "Singapore",
        "Malaysia",
        "Philippines",
    ]

    available_defaults = [
        country for country in preferred
        if country in df["economy"].values
    ]

    selected_countries = st.multiselect(
        "Select economies",
        options=sorted(df["economy"].unique().tolist()),
        default=available_defaults,
        key="global_country_selector",
    )

    if selected_countries:

        selected = df[
            df["economy"].isin(selected_countries)
        ].copy()

        comparison_long = selected.melt(
            id_vars="economy",
            value_vars=[
                "exports_billion_usd",
                "imports_billion_usd",
            ],
            var_name="trade_flow",
            value_name="value",
        )

        comparison_long["trade_flow"] = (
            comparison_long["trade_flow"].map({
                "exports_billion_usd": "Exports",
                "imports_billion_usd": "Imports",
            })
        )

        fig_country = px.bar(
            comparison_long,
            x="economy",
            y="value",
            color="trade_flow",
            barmode="group",
            color_discrete_map={
                "Exports": "#A78BFA",
                "Imports": "#55C7D5",
            },
            labels={
                "economy": "Economy",
                "value": "Trade value (USD billions)",
                "trade_flow": "Trade direction",
            },
        )

        fig_country.update_layout(
            template="plotly_dark",
            height=430,
            margin=dict(l=15, r=20, t=35, b=15),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="center",
                x=0.5,
            ),
        )

        fig_country.update_yaxes(
            gridcolor="rgba(255,255,255,0.09)",
        )

        st.plotly_chart(fig_country, width="stretch")

        comparison_table = selected[
            [
                "economy",
                "exports_billion_usd",
                "imports_billion_usd",
                "net_trade_balance_billion_usd",
                "trade_position",
            ]
        ].rename(
            columns={
                "economy": "Economy",
                "exports_billion_usd": "Exports (USD B)",
                "imports_billion_usd": "Imports (USD B)",
                "net_trade_balance_billion_usd": "Net balance (USD B)",
                "trade_position": "Trade position",
            }
        )

        with st.expander("View country comparison data"):
            st.dataframe(
                comparison_table.round(3),
                width="stretch",
                hide_index=True,
            )

    else:
        st.info("Select at least one economy to compare.")

    # ======================================================
    # GLOBAL INTELLIGENCE
    # ======================================================

    st.markdown("---")
    st.markdown("## 05 · Global intelligence")

    leading_exporter = df.loc[
        df["exports_billion_usd"].idxmax()
    ]

    leading_importer = df.loc[
        df["imports_billion_usd"].idxmax()
    ]

    leading_surplus = df.loc[
        df["net_trade_balance_billion_usd"].idxmax()
    ]

    leading_deficit = df.loc[
        df["net_trade_balance_billion_usd"].idxmin()
    ]

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Export leadership")
        st.write(
            f"**{leading_exporter['economy']}** leads the dataset "
            f"with exports of "
            f"**{format_billion(leading_exporter['exports_billion_usd'])}**."
        )

        st.markdown("### Import leadership")
        st.write(
            f"**{leading_importer['economy']}** records the largest "
            f"imports at "
            f"**{format_billion(leading_importer['imports_billion_usd'])}**."
        )

    with col2:
        st.markdown("### Largest trade surplus")
        st.write(
            f"**{leading_surplus['economy']}** has the largest "
            f"positive trade balance at "
            f"**{format_billion(leading_surplus['net_trade_balance_billion_usd'])}**."
        )

        st.markdown("### Largest trade deficit")
        st.write(
            f"**{leading_deficit['economy']}** has the largest "
            f"negative trade balance at "
            f"**{format_billion(leading_deficit['net_trade_balance_billion_usd'])}**."
        )

    st.markdown("---")

    st.caption(
        "Source: Project processed global trade dataset · "
        "2025 · HS 8542 · Values in USD billions. "
        "The comparison represents reported trade values in the supplied dataset."
    )
