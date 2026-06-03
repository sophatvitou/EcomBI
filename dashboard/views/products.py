import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.api import get_top_products, get_product_pairs, get_category_summary


def render():
    st.markdown('<div class="page-title">📦 Products</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Catalogue performance, top sellers, and frequently co-purchased pairs.</div>', unsafe_allow_html=True)

    # ── Sidebar controls ──────────────────────────────────────────────────────
    cat_data = get_category_summary()
    cat_list = ["All"] + sorted([c["category"] for c in cat_data]) if cat_data else ["All"]

    st.markdown('<div class="section-header">🔧 Filters</div>', unsafe_allow_html=True)
    fc1, fc2 = st.columns([2, 3])
    with fc1:
        selected_cat = st.selectbox("Category", cat_list, key="prod_cat")
    with fc2:
        top_n = st.slider("Top N Products", 5, 50, 20, key="prod_topn")

    # ── Fetch ─────────────────────────────────────────────────────────────────
    cat_filter = None if selected_cat == "All" else selected_cat
    products = get_top_products(category=cat_filter, limit=top_n)
    pairs    = get_product_pairs(limit=30)

    # ── KPIs ─────────────────────────────────────────────────────────────────
    if products:
        df = pd.DataFrame(products)
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.markdown(f"""<div class="metric-card">
                <div class="metric-label">Products Shown</div>
                <div class="metric-value">{len(df)}</div></div>""", unsafe_allow_html=True)
        with c2:
            st.markdown(f"""<div class="metric-card green">
                <div class="metric-label">Total Revenue</div>
                <div class="metric-value">${df['total_revenue'].sum():,.0f}</div></div>""", unsafe_allow_html=True)
        with c3:
            st.markdown(f"""<div class="metric-card purple">
                <div class="metric-label">Avg Price</div>
                <div class="metric-value">${df['price'].mean():,.2f}</div></div>""", unsafe_allow_html=True)
        with c4:
            st.markdown(f"""<div class="metric-card orange">
                <div class="metric-label">Avg Rating</div>
                <div class="metric-value">{df['rating'].mean():.2f} ⭐</div></div>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Revenue chart ──────────────────────────────────────────────────
        st.markdown('<div class="section-header">Top Products by Revenue</div>', unsafe_allow_html=True)
        df_chart = df.sort_values("total_revenue", ascending=False).head(15)
        fig = px.bar(
            df_chart,
            x="title", y="total_revenue",
            color="category",
            color_discrete_sequence=px.colors.qualitative.Pastel,
            labels={"title": "", "total_revenue": "Revenue ($)", "category": "Category"},
            text=df_chart["total_revenue"].map("${:,.0f}".format),
        )
        fig.update_traces(textposition="outside", textfont_size=10)
        fig.update_layout(
            plot_bgcolor="white", paper_bgcolor="white",
            margin=dict(l=0, r=0, t=10, b=80),
            height=380,
            xaxis=dict(tickangle=-35),
            yaxis=dict(showgrid=True, gridcolor="#f1f5f9"),
            font=dict(family="Inter", size=11),
            legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="right", x=1),
        )
        st.plotly_chart(fig, use_container_width=True)

        # ── Scatter: Price vs Rating ───────────────────────────────────────
        left, right = st.columns(2)
        with left:
            st.markdown('<div class="section-header">Price vs Rating</div>', unsafe_allow_html=True)
            fig2 = px.scatter(
                df, x="price", y="rating",
                size="total_quantity_sold",
                color="category",
                hover_name="title",
                color_discrete_sequence=px.colors.qualitative.Safe,
                labels={"price": "Price ($)", "rating": "Rating"},
                size_max=30,
            )
            fig2.update_layout(
                plot_bgcolor="white", paper_bgcolor="white",
                margin=dict(l=0, r=0, t=10, b=0), height=320,
                font=dict(family="Inter", size=11),
                legend=dict(orientation="h", yanchor="bottom", y=1.01),
            )
            st.plotly_chart(fig2, use_container_width=True)

        with right:
            st.markdown('<div class="section-header">Units Sold by Category</div>', unsafe_allow_html=True)
            cat_group = df.groupby("category")["total_quantity_sold"].sum().reset_index()
            fig3 = go.Figure(go.Pie(
                labels=cat_group["category"],
                values=cat_group["total_quantity_sold"],
                hole=.5,
                textinfo="label+percent",
                marker=dict(colors=px.colors.qualitative.Pastel),
            ))
            fig3.update_layout(
                margin=dict(l=0, r=0, t=10, b=0), height=320,
                plot_bgcolor="white", paper_bgcolor="white",
                showlegend=False, font=dict(family="Inter"),
            )
            st.plotly_chart(fig3, use_container_width=True)

        # ── Data table ────────────────────────────────────────────────────
        st.markdown('<div class="section-header">Product Catalogue</div>', unsafe_allow_html=True)
        df_display = df[["product_id","title","category","brand","price","rating",
                          "stock_level","total_quantity_sold","total_revenue"]].copy()
        df_display.columns = ["ID","Product","Category","Brand","Price ($)",
                               "Rating","Stock","Units Sold","Revenue ($)"]
        df_display["Price ($)"] = df_display["Price ($)"].map("${:,.2f}".format)
        df_display["Revenue ($)"] = df_display["Revenue ($)"].map("${:,.0f}".format)
        df_display["Rating"] = df_display["Rating"].map("{:.1f} ⭐".format)
        st.dataframe(df_display, use_container_width=True, hide_index=True)

    else:
        st.warning("No product data returned from the API.")

    # ── Product Pairs ─────────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-header">🔗 Frequently Bought Together (Pre-computed)</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="info-box">These pairs are pre-computed in the database mart. '
        'The live FP-Growth model on the <b>Recommendations</b> page trains in real time from cart data.</div>',
        unsafe_allow_html=True,
    )

    if pairs:
        df_pairs = pd.DataFrame(pairs)
        df_pairs_display = df_pairs[["product_a_name","product_b_name",
                                      "times_bought_together","confidence_score"]].copy()
        df_pairs_display.columns = ["Product A","Product B","Times Together","Confidence"]
        df_pairs_display["Confidence"] = df_pairs_display["Confidence"].map("{:.2%}".format)
        st.dataframe(df_pairs_display, use_container_width=True, hide_index=True)
    else:
        st.info("No product pair data available.")
