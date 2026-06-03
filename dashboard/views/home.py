import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.api import (
    get_category_summary,
    get_top_products,
    get_gender_insights,
    get_revenue,
)


def render():
    # ── Hero ──────────────────────────────────────────────────────────────────
    st.markdown("""
    <div style="background:linear-gradient(135deg,#1e3a5f 0%,#1e40af 50%,#312e81 100%);
                border-radius:16px;padding:2.5rem 2.5rem 2rem;margin-bottom:2rem;
                box-shadow:0 4px 20px rgba(30,64,175,.3);">
        <div style="font-size:.8rem;font-weight:600;color:#93c5fd;letter-spacing:.1em;
                    text-transform:uppercase;margin-bottom:.5rem;">
            E-Commerce Analytics Platform
        </div>
        <div style="font-size:2.1rem;font-weight:800;color:white;line-height:1.2;margin-bottom:.6rem;">
            Business Intelligence Dashboard
        </div>
        <div style="font-size:1rem;color:#bfdbfe;max-width:600px;line-height:1.6;">
            Unified view of product performance, revenue trends, customer behaviour,
            and AI-powered product recommendations using the FP-Growth algorithm.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Load data ─────────────────────────────────────────────────────────────
    categories = get_category_summary()
    top_prods  = get_top_products(limit=50)
    gender     = get_gender_insights()
    revenue    = get_revenue(limit=500)

    # ── KPI row ───────────────────────────────────────────────────────────────
    col1, col2, col3, col4 = st.columns(4)

    total_rev = 0
    total_orders = 0
    total_products = 0

    if categories:
        df_cat = pd.DataFrame(categories)
        total_rev = df_cat["total_revenue"].sum()
        total_products = int(df_cat["total_products"].sum())

    if revenue:
        df_rev = pd.DataFrame(revenue)
        total_orders = len(df_rev)
        avg_order = df_rev["total_amount"].mean() if len(df_rev) else 0

    total_customers = 0
    if gender:
        df_g = pd.DataFrame(gender)
        total_customers = int(df_g["total_customers"].sum())

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Total Revenue</div>
            <div class="metric-value">${total_rev:,.0f}</div>
            <div class="metric-sub">Across all categories</div>
        </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card green">
            <div class="metric-label">Total Products</div>
            <div class="metric-value">{total_products:,}</div>
            <div class="metric-sub">Active SKUs in catalogue</div>
        </div>""", unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card purple">
            <div class="metric-label">Total Customers</div>
            <div class="metric-value">{total_customers:,}</div>
            <div class="metric-sub">Registered users</div>
        </div>""", unsafe_allow_html=True)

    with col4:
        aov = avg_order if revenue else 0
        st.markdown(f"""
        <div class="metric-card orange">
            <div class="metric-label">Avg Order Value</div>
            <div class="metric-value">${aov:,.2f}</div>
            <div class="metric-sub">Per cart transaction</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Charts row ────────────────────────────────────────────────────────────
    left, right = st.columns([3, 2])

    with left:
        st.markdown('<div class="section-header">Revenue by Category</div>', unsafe_allow_html=True)
        if categories:
            df_cat = pd.DataFrame(categories).sort_values("total_revenue", ascending=True)
            fig = go.Figure(go.Bar(
                x=df_cat["total_revenue"],
                y=df_cat["category"],
                orientation="h",
                marker=dict(
                    color=df_cat["total_revenue"],
                    colorscale="Blues",
                    showscale=False,
                ),
                text=[f"${v:,.0f}" for v in df_cat["total_revenue"]],
                textposition="outside",
            ))
            fig.update_layout(
                margin=dict(l=0, r=80, t=10, b=0),
                height=340,
                plot_bgcolor="white",
                paper_bgcolor="white",
                xaxis=dict(showgrid=True, gridcolor="#f1f5f9", showticklabels=False),
                yaxis=dict(showgrid=False),
                font=dict(family="Inter", size=12),
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No category data available.")

    with right:
        st.markdown('<div class="section-header">Customer Gender Split</div>', unsafe_allow_html=True)
        if gender:
            df_g = pd.DataFrame(gender)
            fig2 = go.Figure(go.Pie(
                labels=df_g["gender"],
                values=df_g["total_customers"],
                hole=.55,
                marker=dict(colors=["#3b82f6", "#8b5cf6", "#10b981"]),
                textinfo="label+percent",
                textfont=dict(size=13),
            ))
            fig2.update_layout(
                margin=dict(l=0, r=0, t=10, b=0),
                height=340,
                plot_bgcolor="white",
                paper_bgcolor="white",
                showlegend=False,
                font=dict(family="Inter"),
            )
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("No gender data available.")

    # ── Top products table ────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Top Selling Products (by Revenue)</div>', unsafe_allow_html=True)
    if top_prods:
        df_tp = pd.DataFrame(top_prods).head(10)
        df_tp = df_tp[["title", "category", "brand", "price", "rating",
                        "total_quantity_sold", "total_revenue"]]
        df_tp.columns = ["Product", "Category", "Brand", "Price ($)",
                          "Rating", "Units Sold", "Revenue ($)"]
        df_tp["Price ($)"] = df_tp["Price ($)"].map("${:,.2f}".format)
        df_tp["Revenue ($)"] = df_tp["Revenue ($)"].map("${:,.0f}".format)
        df_tp["Rating"] = df_tp["Rating"].map("{:.1f} ⭐".format)
        st.dataframe(df_tp, use_container_width=True, hide_index=True)
    else:
        st.info("No product data available.")

    # ── Quick links ───────────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-header">Quick Navigation</div>', unsafe_allow_html=True)
    q1, q2, q3, q4 = st.columns(4)

    cards = [
        ("📦", "Products", "Top products, pairs & catalogue", "Products"),
        ("💰", "Sales & Revenue", "Revenue, discounts & cart data", "Sales"),
        ("📊", "Customer Insights", "Gender & location analytics", "Insights"),
        ("🤖", "Recommendations", "FP-Growth ML engine", "Recommendations"),
    ]

    for col, (icon, title, desc, page_key) in zip([q1, q2, q3, q4], cards):
        with col:
            st.markdown(f"""
            <div style="background:white;border-radius:12px;padding:1.2rem;
                        box-shadow:0 1px 3px rgba(0,0,0,.08);border:1px solid #e2e8f0;
                        text-align:center;cursor:pointer;height:140px;">
                <div style="font-size:2rem;margin-bottom:.5rem;">{icon}</div>
                <div style="font-weight:700;color:#1e293b;font-size:.95rem;">{title}</div>
                <div style="color:#64748b;font-size:.78rem;margin-top:.3rem;">{desc}</div>
            </div>""", unsafe_allow_html=True)
            if st.button(f"Go to {title}", key=f"home_nav_{page_key}", use_container_width=True):
                st.session_state.page = page_key
                st.rerun()
