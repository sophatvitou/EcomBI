import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.api import get_revenue, get_category_summary, get_discount_analysis


def render():
    st.markdown('<div class="page-title">💰 Sales & Revenue</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Revenue trends, discount impact analysis, and category-level performance.</div>', unsafe_allow_html=True)

    # ── Fetch data ────────────────────────────────────────────────────────────
    revenue    = get_revenue(limit=500)
    categories = get_category_summary()
    discounts  = get_discount_analysis()

    # ── KPIs ─────────────────────────────────────────────────────────────────
    if revenue and categories:
        df_rev  = pd.DataFrame(revenue)
        df_cat  = pd.DataFrame(categories)
        df_disc = pd.DataFrame(discounts) if discounts else pd.DataFrame()

        total_gross  = df_cat["total_revenue"].sum()
        total_disc   = df_disc["total_discount_given"].sum() if not df_disc.empty else 0
        avg_savings  = df_rev["discount_savings"].mean()
        total_carts  = len(df_rev)

        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.markdown(f"""<div class="metric-card">
                <div class="metric-label">Gross Revenue</div>
                <div class="metric-value">${total_gross:,.0f}</div>
                <div class="metric-sub">All categories combined</div></div>""", unsafe_allow_html=True)
        with c2:
            st.markdown(f"""<div class="metric-card red">
                <div class="metric-label">Total Discounts Given</div>
                <div class="metric-value">${total_disc:,.0f}</div>
                <div class="metric-sub">Revenue reduction</div></div>""", unsafe_allow_html=True)
        with c3:
            st.markdown(f"""<div class="metric-card green">
                <div class="metric-label">Avg Discount Savings</div>
                <div class="metric-value">${avg_savings:,.2f}</div>
                <div class="metric-sub">Per cart</div></div>""", unsafe_allow_html=True)
        with c4:
            st.markdown(f"""<div class="metric-card purple">
                <div class="metric-label">Carts Analysed</div>
                <div class="metric-value">{total_carts:,}</div>
                <div class="metric-sub">Loaded from API</div></div>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Category revenue vs discount ──────────────────────────────────
        left, right = st.columns(2)

        with left:
            st.markdown('<div class="section-header">Category Revenue Breakdown</div>', unsafe_allow_html=True)
            fig1 = px.bar(
                df_cat.sort_values("total_revenue", ascending=True),
                x="total_revenue", y="category",
                orientation="h",
                color="avg_rating",
                color_continuous_scale="Blues",
                labels={"total_revenue": "Revenue ($)", "category": "", "avg_rating": "Avg Rating"},
                text=df_cat.sort_values("total_revenue", ascending=True)["total_revenue"].map("${:,.0f}".format),
            )
            fig1.update_traces(textposition="outside")
            fig1.update_layout(
                plot_bgcolor="white", paper_bgcolor="white",
                margin=dict(l=0, r=80, t=10, b=0), height=320,
                font=dict(family="Inter", size=11),
                coloraxis_showscale=False,
            )
            st.plotly_chart(fig1, use_container_width=True)

        with right:
            st.markdown('<div class="section-header">Avg Price vs Avg Rating by Category</div>', unsafe_allow_html=True)
            fig2 = px.scatter(
                df_cat, x="avg_price", y="avg_rating",
                size="total_units_sold", color="category",
                hover_name="category",
                color_discrete_sequence=px.colors.qualitative.Vivid,
                labels={"avg_price": "Avg Price ($)", "avg_rating": "Avg Rating"},
                size_max=40,
            )
            fig2.update_layout(
                plot_bgcolor="white", paper_bgcolor="white",
                margin=dict(l=0, r=0, t=10, b=0), height=320,
                font=dict(family="Inter", size=11),
                showlegend=False,
            )
            st.plotly_chart(fig2, use_container_width=True)

        # ── Discount analysis ─────────────────────────────────────────────
        if not df_disc.empty:
            st.markdown('<div class="section-header">Discount Impact by Category</div>', unsafe_allow_html=True)
            disc_left, disc_right = st.columns(2)

            with disc_left:
                fig3 = go.Figure()
                df_disc_s = df_disc.sort_values("gross_revenue", ascending=True)
                fig3.add_trace(go.Bar(
                    name="Net Revenue", y=df_disc_s["category"],
                    x=df_disc_s["net_revenue"], orientation="h",
                    marker_color="#3b82f6",
                ))
                fig3.add_trace(go.Bar(
                    name="Discount Given", y=df_disc_s["category"],
                    x=df_disc_s["total_discount_given"], orientation="h",
                    marker_color="#f87171",
                ))
                fig3.update_layout(
                    barmode="stack", plot_bgcolor="white", paper_bgcolor="white",
                    margin=dict(l=0, r=0, t=10, b=0), height=300,
                    font=dict(family="Inter", size=11),
                    legend=dict(orientation="h", yanchor="bottom", y=1.01),
                    xaxis=dict(showgrid=True, gridcolor="#f1f5f9"),
                )
                st.plotly_chart(fig3, use_container_width=True)

            with disc_right:
                fig4 = px.bar(
                    df_disc.sort_values("discount_percentage", ascending=False),
                    x="category", y="discount_percentage",
                    color="discount_percentage",
                    color_continuous_scale="Reds",
                    labels={"discount_percentage": "Discount %", "category": ""},
                    text=df_disc.sort_values("discount_percentage", ascending=False)["discount_percentage"].map("{:.1f}%".format),
                )
                fig4.update_traces(textposition="outside")
                fig4.update_layout(
                    plot_bgcolor="white", paper_bgcolor="white",
                    margin=dict(l=0, r=0, t=10, b=60), height=300,
                    font=dict(family="Inter", size=11),
                    xaxis=dict(tickangle=-25),
                    coloraxis_showscale=False,
                )
                st.plotly_chart(fig4, use_container_width=True)

        # ── Revenue distribution ──────────────────────────────────────────
        st.markdown('<div class="section-header">Cart Revenue Distribution</div>', unsafe_allow_html=True)
        fig5 = px.histogram(
            df_rev, x="total_amount", nbins=40,
            color_discrete_sequence=["#3b82f6"],
            labels={"total_amount": "Cart Total ($)", "count": "Number of Carts"},
        )
        fig5.update_layout(
            plot_bgcolor="white", paper_bgcolor="white",
            margin=dict(l=0, r=0, t=10, b=0), height=280,
            font=dict(family="Inter", size=11),
            yaxis=dict(showgrid=True, gridcolor="#f1f5f9"),
            bargap=0.05,
        )
        st.plotly_chart(fig5, use_container_width=True)

        # ── Data table ────────────────────────────────────────────────────
        st.markdown('<div class="section-header">Cart Revenue Detail</div>', unsafe_allow_html=True)
        df_show = df_rev.copy()
        df_show["total_amount"]       = df_show["total_amount"].map("${:,.2f}".format)
        df_show["discounted_amount"]  = df_show["discounted_amount"].map("${:,.2f}".format)
        df_show["discount_savings"]   = df_show["discount_savings"].map("${:,.2f}".format)
        df_show.columns = ["Cart ID","User ID","Items","Total Amount",
                            "After Discount","Savings"]
        st.dataframe(df_show, use_container_width=True, hide_index=True)

    else:
        st.warning("Revenue or category data not available from the API.")
