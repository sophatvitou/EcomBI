import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.api import get_gender_insights, get_location_insights, get_user_orders


def render():
    st.markdown('<div class="page-title">📊 Customer Insights</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Spending behaviour by gender, location-level revenue, and individual user order profiles.</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-header">🔧 Filters</div>', unsafe_allow_html=True)
    fc1, fc2 = st.columns(2)
    with fc1:
        state_filter = st.text_input("Filter by State", placeholder="e.g. California", key="ins_state")
    with fc2:
        gender_filter = st.selectbox("Gender", ["All", "male", "female", "other"], key="ins_gender")
        
    gender_data   = get_gender_insights()
    location_data = get_location_insights(
        state=state_filter if state_filter else None, limit=200
    )
    user_data = get_user_orders(
        state=state_filter if state_filter else None,
        gender=None if gender_filter == "All" else gender_filter,
        limit=100,
    )

    # ── Gender section ────────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Gender Analytics</div>', unsafe_allow_html=True)

    if gender_data:
        df_g = pd.DataFrame(gender_data)

        g1, g2, g3 = st.columns(3)
        for col, row in zip([g1, g2, g3], df_g.to_dict("records")):
            with col:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">{row['gender']}</div>
                    <div class="metric-value">{row['total_customers']:,}</div>
                    <div class="metric-sub">customers · ${row['total_spent']:,.0f} total spent</div>
                </div>""", unsafe_allow_html=True)

        gc1, gc2 = st.columns(2)
        with gc1:
            fig1 = go.Figure()
            metrics = ["total_spent", "total_after_discount"]
            colors  = ["#3b82f6", "#10b981"]
            for metric, color in zip(metrics, colors):
                fig1.add_trace(go.Bar(
                    name=metric.replace("_", " ").title(),
                    x=df_g["gender"], y=df_g[metric],
                    marker_color=color,
                    text=df_g[metric].map("${:,.0f}".format),
                    textposition="outside",
                ))
            fig1.update_layout(
                barmode="group", plot_bgcolor="white", paper_bgcolor="white",
                margin=dict(l=0, r=0, t=10, b=0), height=300,
                font=dict(family="Inter", size=11),
                legend=dict(orientation="h", yanchor="bottom", y=1.01),
                yaxis=dict(showgrid=True, gridcolor="#f1f5f9"),
            )
            st.plotly_chart(fig1, use_container_width=True)

        with gc2:
            fig2 = px.bar(
                df_g, x="gender", y="avg_order_value",
                color="gender",
                color_discrete_sequence=["#3b82f6","#8b5cf6","#10b981"],
                text=df_g["avg_order_value"].map("${:,.2f}".format),
                labels={"avg_order_value": "Avg Order Value ($)", "gender": ""},
                title="Avg Order Value by Gender",
            )
            fig2.update_traces(textposition="outside")
            fig2.update_layout(
                plot_bgcolor="white", paper_bgcolor="white",
                margin=dict(l=0, r=0, t=30, b=0), height=300,
                font=dict(family="Inter", size=11), showlegend=False,
                yaxis=dict(showgrid=True, gridcolor="#f1f5f9"),
            )
            st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("No gender insight data available.")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Location section ──────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Location Analytics</div>', unsafe_allow_html=True)

    if location_data:
        df_loc = pd.DataFrame(location_data)

        # Top states by revenue
        df_state = df_loc.groupby("state").agg(
            total_revenue=("total_revenue", "sum"),
            total_customers=("total_customers", "sum"),
            total_orders=("total_orders", "sum"),
        ).reset_index().sort_values("total_revenue", ascending=False).head(15)

        lc1, lc2 = st.columns([3, 2])
        with lc1:
            fig3 = px.bar(
                df_state.sort_values("total_revenue", ascending=True),
                x="total_revenue", y="state", orientation="h",
                color="total_customers",
                color_continuous_scale="Blues",
                text=df_state.sort_values("total_revenue", ascending=True)["total_revenue"].map("${:,.0f}".format),
                labels={"total_revenue": "Revenue ($)", "state": "", "total_customers": "Customers"},
            )
            fig3.update_traces(textposition="outside")
            fig3.update_layout(
                plot_bgcolor="white", paper_bgcolor="white",
                margin=dict(l=0, r=90, t=10, b=0), height=380,
                font=dict(family="Inter", size=11),
                coloraxis_showscale=False,
            )
            st.plotly_chart(fig3, use_container_width=True)

        with lc2:
            st.markdown("**Top 10 Cities by Revenue**")
            df_city = df_loc.sort_values("total_revenue", ascending=False).head(10)
            for _, row in df_city.iterrows():
                pct = int((row["total_revenue"] / df_loc["total_revenue"].max()) * 100)
                st.markdown(f"""
                <div style="margin-bottom:.7rem;">
                    <div style="display:flex;justify-content:space-between;
                                font-size:.82rem;color:#1e293b;margin-bottom:.2rem;">
                        <span style="font-weight:600;">{row['city']}</span>
                        <span style="color:#64748b;">${row['total_revenue']:,.0f}</span>
                    </div>
                    <div class="rule-bar-bg"><div class="rule-bar-fill" style="width:{pct}%;"></div></div>
                </div>""", unsafe_allow_html=True)

        # Detail table
        st.markdown('<div class="section-header" style="margin-top:1.5rem;">Location Detail Table</div>', unsafe_allow_html=True)
        df_loc_show = df_loc[["state","city","total_customers","total_orders",
                               "total_revenue","avg_order_value"]].copy()
        df_loc_show["total_revenue"]    = df_loc_show["total_revenue"].map("${:,.0f}".format)
        df_loc_show["avg_order_value"]  = df_loc_show["avg_order_value"].map("${:,.2f}".format)
        df_loc_show.columns = ["State","City","Customers","Orders","Revenue","Avg Order"]
        st.dataframe(df_loc_show, use_container_width=True, hide_index=True)

    else:
        st.info("No location data available.")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── User orders ───────────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Customer Order Profiles</div>', unsafe_allow_html=True)
    if user_data:
        df_u = pd.DataFrame(user_data)
        df_u["full_name"] = df_u["first_name"] + " " + df_u["last_name"]
        df_u_show = df_u[["user_id","full_name","gender","city","state",
                           "total_orders","total_spent","total_after_discount"]].copy()
        df_u_show["total_spent"]          = df_u_show["total_spent"].map("${:,.2f}".format)
        df_u_show["total_after_discount"] = df_u_show["total_after_discount"].map("${:,.2f}".format)
        df_u_show.columns = ["ID","Name","Gender","City","State","Orders","Total Spent","After Discount"]
        st.dataframe(df_u_show, use_container_width=True, hide_index=True)
    else:
        st.info("No user data available.")
