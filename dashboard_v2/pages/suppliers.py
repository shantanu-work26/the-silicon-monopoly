
import streamlit as st
import pandas as pd
import plotly.express as px


def render_suppliers(data):

    # ======================================================
    # DATA PREPARATION
    # ======================================================

    suppliers = data["supplier_dependency"].copy()
    exposure = data["disruption_exposure"].copy()

    suppliers["supplier_share_pct"] = pd.to_numeric(
        suppliers["supplier_share_pct"], errors="coerce"
    )
    suppliers["import_value_billion_usd"] = pd.to_numeric(
        suppliers["import_value_billion_usd"], errors="coerce"
    )

    suppliers = (
        suppliers.dropna(subset=["supplier", "supplier_share_pct"])
        .sort_values("import_value_billion_usd", ascending=False)
        .reset_index(drop=True)
    )

    if suppliers.empty:
        st.error("No supplier data is available.")
        return

    total_imports = suppliers["import_value_billion_usd"].sum()
    total_share = suppliers["supplier_share_pct"].sum()

    top_supplier = suppliers.iloc[0]
    top_three_share = suppliers.head(3)["supplier_share_pct"].sum()
    top_five_share = suppliers.head(5)["supplier_share_pct"].sum()

    # Herfindahl-Hirschman Index calculated from supplier shares.
    hhi = (suppliers["supplier_share_pct"] ** 2).sum()

    # ======================================================
    # HERO
    # ======================================================

    st.markdown(
        '<div class="eyebrow">SUPPLIER INTELLIGENCE · INDIA</div>',
        unsafe_allow_html=True,
    )

    st.title("Who Supplies India?")

    st.write(
        "Explore the economies behind India's integrated-circuit imports, "
        "measure supplier concentration and understand potential "
        "supply-chain exposure."
    )

    st.caption(
        "2025 supplier dataset · HS 8542 · Values in USD billions"
    )

    st.divider()

    # ======================================================
    # 01 — SUPPLIER DEPENDENCY
    # ======================================================

    st.header("01 · India's supplier dependency")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total supplier imports",
        f"${total_imports:.2f}B",
        help="Total import value represented in the supplier dataset.",
    )

    c2.metric(
        "Largest supplier",
        top_supplier["supplier"],
        f"{top_supplier['supplier_share_pct']:.1f}% of imports",
    )

    c3.metric(
        "Top three suppliers",
        f"{top_three_share:.2f}%",
        help="Combined import share of India's three largest suppliers.",
    )

    c4.metric(
        "Top five suppliers",
        f"{top_five_share:.2f}%",
        help="Combined import share of India's five largest suppliers.",
    )

    st.markdown(
        f"""
        <div class="insight-box">
            <div class="eyebrow">THE BIG PICTURE</div>
            India's three largest supplier categories account for
            <b>{top_three_share:.2f}%</b> of the recorded integrated-circuit
            imports. This indicates substantial concentration in the
            reported sourcing network.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    # ======================================================
    # 02 — SUPPLIER RANKING
    # ======================================================

    st.header("02 · Where does India source its chips?")

    st.write(
        "Ranked by import value. Select the chart bars to explore "
        "the relative importance of each supplier."
    )

    top_n = st.slider(
        "Number of suppliers to display",
        min_value=5,
        max_value=min(20, len(suppliers)),
        value=min(10, len(suppliers)),
        key="supplier_top_n",
    )

    chart_data = suppliers.head(top_n).sort_values(
        "import_value_billion_usd", ascending=True
    )

    fig = px.bar(
        chart_data,
        x="import_value_billion_usd",
        y="supplier",
        orientation="h",
        text="supplier_share_pct",
        custom_data=["supplier_share_pct"],
    )

    fig.update_traces(
        marker_color="#55C6D4",
        texttemplate="%{text:.1f}%",
        textposition="outside",
        hovertemplate=(
            "<b>%{y}</b><br>"
            "Import value: $%{x:.2f}B<br>"
            "Import share: %{customdata[0]:.2f}%"
            "<extra></extra>"
        ),
        cliponaxis=False,
    )

    fig.update_layout(
        height=max(430, top_n * 43),
        xaxis_title="Import value (USD billions)",
        yaxis_title="",
        showlegend=False,
        margin=dict(l=20, r=65, t=25, b=45),
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Supplier shares are calculated against India's 2025 HS 8542 "
        "imports. 'Other Asia, nes' is retained as reported in the source."
    )

    st.divider()

    # ======================================================
    # 03 — CONCENTRATION INTELLIGENCE
    # ======================================================

    st.header("03 · How concentrated is India's supply network?")

    left, right = st.columns(2)

    with left:

        st.subheader("Supplier concentration")

        st.metric(
            "Supplier concentration index (HHI)",
            f"{hhi:,.0f}",
            help=(
                "HHI is calculated by adding the squared percentage shares "
                "of all suppliers. Higher values indicate greater "
                "concentration."
            ),
        )

        st.write(
            "The Herfindahl-Hirschman Index (HHI) measures how concentrated "
            "imports are across suppliers. A larger value means a greater "
            "portion of imports is associated with fewer suppliers."
        )

        st.caption(
            "Calculated from the reported supplier-share percentages."
        )

    with right:

        st.subheader("Import share concentration")

        concentration = pd.DataFrame({
            "Supplier group": [
                "Largest supplier",
                "Top 3 suppliers",
                "Top 5 suppliers",
            ],
            "Import share": [
                top_supplier["supplier_share_pct"],
                top_three_share,
                top_five_share,
            ],
        })

        fig_concentration = px.bar(
            concentration,
            x="Supplier group",
            y="Import share",
            text="Import share",
        )

        fig_concentration.update_traces(
            marker_color="#A78BFA",
            texttemplate="%{text:.1f}%",
            textposition="outside",
            cliponaxis=False,
        )

        fig_concentration.update_layout(
            height=350,
            yaxis_title="Share of imports (%)",
            xaxis_title="",
            showlegend=False,
            margin=dict(l=15, r=25, t=25, b=40),
            yaxis=dict(range=[0, 110]),
        )

        st.plotly_chart(
            fig_concentration,
            use_container_width=True,
        )

    st.divider()

    # ======================================================
    # 04 — SUPPLIER DATA EXPLORER
    # ======================================================

    st.header("04 · Explore supplier data")

    st.write(
        "Inspect the underlying import values and supplier shares."
    )

    supplier_table = suppliers[
        ["supplier", "import_value_billion_usd", "supplier_share_pct"]
    ].copy()

    supplier_table.columns = [
        "Supplier",
        "Import value (USD B)",
        "Import share (%)",
    ]

    supplier_table["Import value (USD B)"] = (
        supplier_table["Import value (USD B)"].round(3)
    )

    supplier_table["Import share (%)"] = (
        supplier_table["Import share (%)"].round(2)
    )

    st.dataframe(
        supplier_table,
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    
    # ======================================================
    # 05 — DISRUPTION EXPOSURE
    # ======================================================

    st.header("05 · Where could supply disruptions matter?")

    st.write(
        "Explore product categories associated with concentrated "
        "supplier exposure."
    )

    required_columns = {
        "cmdDesc",
        "largest_supplier",
        "exposed_imports_billion",
    }

    if required_columns.issubset(exposure.columns):

        exposure_chart = exposure.copy()

        exposure_chart["exposed_imports_billion"] = pd.to_numeric(
            exposure_chart["exposed_imports_billion"],
            errors="coerce",
        )

        exposure_chart = (
            exposure_chart
            .dropna(subset=["exposed_imports_billion", "cmdDesc"])
            .sort_values("exposed_imports_billion", ascending=False)
            .head(10)
            .copy()
        )

        # Create readable chart labels while preserving original descriptions.
        def shorten_product_name(description):
            name = str(description).lower()

            if "processors and controllers" in name:
                return "Processors & controllers"
            elif "memories" in name:
                return "Memory chips"
            elif "amplifiers" in name:
                return "Amplifiers"
            elif "parts of electronic integrated circuits" in name:
                return "IC parts"
            elif "n.e.c." in name:
                return "Other integrated circuits"
            else:
                return str(description)[:35] + (
                    "..." if len(str(description)) > 35 else ""
                )

        exposure_chart["product_label"] = (
            exposure_chart["cmdDesc"].apply(shorten_product_name)
        )

        exposure_chart = exposure_chart.sort_values(
            "exposed_imports_billion",
            ascending=True,
        )

        fig_exposure = px.bar(
            exposure_chart,
            x="exposed_imports_billion",
            y="product_label",
            color="largest_supplier",
            orientation="h",
            labels={
                "exposed_imports_billion": "Exposed imports (USD billions)",
                "product_label": "Product category",
                "largest_supplier": "Largest supplier",
            },
            hover_data={
                "cmdDesc": True,
                "largest_supplier": True,
                "exposed_imports_billion": ":.3f",
                "product_label": False,
            },
            color_discrete_sequence=[
                "#56C5D0",
                "#A78BFA",
                "#F59E9B",
                "#60A5FA",
                "#34D399",
            ],
        )

        fig_exposure.update_layout(
            height=540,
            margin=dict(l=25, r=35, t=75, b=55),
            legend=dict(
                title="Largest supplier",
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="left",
                x=0,
            ),
            plot_bgcolor="#0D1725",
            paper_bgcolor="#0D1725",
            font=dict(color="#DCE6F1"),
            xaxis=dict(
                showgrid=True,
                gridcolor="rgba(150, 170, 190, 0.15)",
                zeroline=False,
            ),
            yaxis=dict(
                title="",
                automargin=True,
                tickfont=dict(size=12),
            ),
        )

        st.plotly_chart(
            fig_exposure,
            use_container_width=True,
        )

        st.info(
            "Exposure is a sensitivity measure based on supplier concentration. "
            "It does not represent a forecast, probability of disruption "
            "or predicted financial loss."
        )

    else:
        st.warning(
            "The disruption dataset does not contain all expected columns. "
            "This section needs further data validation."
        )

    # ======================================================
    # FOOTER
    # ======================================================

    st.divider()

    st.caption(
        "Source: Project processed datasets · UN Comtrade-derived data · "
        "2025 · HS 8542 · Values shown in USD billions."
    )
