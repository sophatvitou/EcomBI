"""
Recommendations Page — Admin View
===================================
Powered by pre-computed FP-Growth rules stored in the database mart.
The DAG trains and updates the model on a schedule automatically.

The API now returns product names, category, brand, price, and rating
directly — no separate product lookup needed.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.api import get_all_recommendations, get_recommendations_for_product


# ── Data fetching (cached) ────────────────────────────────────────────────────

@st.cache_data(ttl=300, show_spinner=False)
def load_all_rules():
    return get_all_recommendations(min_confidence=0.0, min_lift=0.0, limit=1000)


# ── Helpers ───────────────────────────────────────────────────────────────────

def likely_label(conf: float) -> str:
    if conf >= 0.75: return "Very Likely"
    if conf >= 0.50: return "Likely"
    if conf >= 0.30: return "Sometimes"
    return "Occasionally"


def likely_color(conf: float) -> str:
    if conf >= 0.75: return "#10b981"
    if conf >= 0.50: return "#3b82f6"
    if conf >= 0.30: return "#f59e0b"
    return "#94a3b8"


def association_strength(lift: float) -> str:
    if lift >= 3:   return "Very Strong"
    if lift >= 2:   return "Strong"
    if lift >= 1.2: return "Moderate"
    return "Weak"


def strength_emoji(lift: float) -> str:
    if lift >= 3:   return "🔥"
    if lift >= 2:   return "✅"
    if lift >= 1.2: return "👍"
    return "➖"


# ── Main render ───────────────────────────────────────────────────────────────

def render():
    st.markdown('<div class="page-title">🤖 Product Recommendations</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="page-sub">AI-powered suggestions showing which products customers '
        'tend to buy together.</div>',
        unsafe_allow_html=True,
    )

    # ── Load all rules ────────────────────────────────────────────────────────
    with st.spinner("Loading recommendation data …"):
        raw_rules = load_all_rules()

    if not raw_rules:
        st.warning("No recommendation data available. Make sure the API is running and the model has been trained.")
        return

    df_rules = pd.DataFrame(raw_rules)

    # ── KPI banner ────────────────────────────────────────────────────────────
    total_rules    = len(df_rules)
    total_products = df_rules["source_item_id"].nunique()
    avg_conf       = df_rules["confidence"].mean()
    top_lift       = df_rules["lift"].max()

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">Total Rules</div>
            <div class="metric-value">{total_rules:,}</div>
            <div class="metric-sub">Product associations found</div></div>""",
            unsafe_allow_html=True)
    with k2:
        st.markdown(f"""<div class="metric-card green">
            <div class="metric-label">Products with Suggestions</div>
            <div class="metric-value">{total_products:,}</div>
            <div class="metric-sub">Source products covered</div></div>""",
            unsafe_allow_html=True)
    with k3:
        st.markdown(f"""<div class="metric-card purple">
            <div class="metric-label">Avg % Likely</div>
            <div class="metric-value">{avg_conf:.0%}</div>
            <div class="metric-sub">Across all rules</div></div>""",
            unsafe_allow_html=True)
    with k4:
        st.markdown(f"""<div class="metric-card orange">
            <div class="metric-label">Strongest Association</div>
            <div class="metric-value">{top_lift:.1f}x</div>
            <div class="metric-sub">Peak association strength</div></div>""",
            unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Two tabs ──────────────────────────────────────────────────────────────
    tab1, tab2 = st.tabs([
        "🔍  Find Recommendations for a Product",
        "📋  All Rules Overview",
    ])

    # ════════════════════════════════════════════════════════════════════════
    # TAB 1 — Product lookup
    # ════════════════════════════════════════════════════════════════════════
    with tab1:
        st.markdown('<div class="section-header">Find Recommendations</div>', unsafe_allow_html=True)
        st.markdown(
            "Search by product name or pick from the list. "
            "The AI will show which products customers are most likely to buy alongside it."
        )

        # Build source product list from rules (names come from API now)
        source_map = {}   # name -> id
        for r in raw_rules:
            pid  = r["source_item_id"]
            name = r.get("source_item_name") or f"Product #{pid}"
            source_map[name] = pid
        sorted_names = sorted(source_map.keys())

        # ── Search + dropdown ─────────────────────────────────────────────
        search_col, pick_col = st.columns([2, 3])
        with search_col:
            search_text = st.text_input(
                "🔎 Type a product name",
                placeholder="e.g. Wireless Headphones",
                key="rec_search",
            )
        with pick_col:
            filtered_names = (
                [n for n in sorted_names if search_text.lower() in n.lower()]
                if search_text.strip() else sorted_names
            )
            if not filtered_names:
                st.warning(f'No products found matching "{search_text}".')
                return
            selected_name = st.selectbox(
                "📦 Or pick from the list",
                options=filtered_names,
                key="rec_pick",
            )

        selected_id = source_map[selected_name]

        # ── Selected product info card ────────────────────────────────────
        # Get source product details from the first rule that has this source
        src_rule = next(
            (r for r in raw_rules if r["source_item_id"] == selected_id), {}
        )
        src_cat = src_rule.get("source_item_category") or "—"

        st.markdown(f"""
        <div style="background:linear-gradient(135deg,#1e3a5f,#1e40af);
                    border-radius:12px;padding:1.2rem 1.6rem;
                    margin:1rem 0 1.5rem;display:flex;
                    align-items:center;gap:1.5rem;">
            <div style="font-size:2.5rem;">📦</div>
            <div>
                <div style="color:#93c5fd;font-size:.7rem;font-weight:600;
                            text-transform:uppercase;letter-spacing:.08em;">
                    Selected Product
                </div>
                <div style="color:white;font-size:1.1rem;font-weight:700;margin:.2rem 0;">
                    {selected_name}
                </div>
                <div style="color:#bfdbfe;font-size:.82rem;">
                    Category: {src_cat}
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ── Fetch recommendations ─────────────────────────────────────────
        recs = get_recommendations_for_product(selected_id, limit=10)

        if not recs:
            st.info(
                f"No recommendations found for **{selected_name}**. "
                "This product may not have enough purchase history yet."
            )
            return

        df_recs = pd.DataFrame(recs).sort_values("confidence", ascending=False)

        st.markdown(
            f'<div class="section-header">Customers who buy '
            f'<span style="color:#3b82f6;">{selected_name}</span>'
            f' also tend to buy ...</div>',
            unsafe_allow_html=True,
        )

        # ── Build all cards in ONE markdown call ──────────────────────────
        cards_html = ""
        for rank, (_, row) in enumerate(df_recs.iterrows(), 1):
            rec_name   = row.get("recommended_item_name")   or f"Product #{row['recommended_item_id']}"
            rec_cat    = row.get("recommended_item_category") or "—"
            rec_brand  = row.get("recommended_item_brand")    or "—"
            rec_price  = row.get("recommended_item_price")
            rec_rating = row.get("recommended_item_rating")

            price_str  = f"${rec_price:,.2f}" if rec_price is not None else "—"
            rating_str = f"{rec_rating:.1f} &#11088;" if rec_rating is not None else "—"

            conf      = float(row["confidence"])
            conf_pct  = int(conf * 100)
            lift      = float(row["lift"])
            support   = float(row["support"])
            label     = likely_label(conf)
            color     = likely_color(conf)
            emoji     = strength_emoji(lift)
            strength  = association_strength(lift)
            medal     = {1: "🥇", 2: "🥈", 3: "🥉"}.get(rank, f"#{rank}")

            cards_html += f"""
            <div style="background:white;border-radius:12px;padding:1.2rem 1.5rem;
                        margin-bottom:.9rem;border:1px solid #e2e8f0;
                        box-shadow:0 1px 4px rgba(0,0,0,.06);">
                <div style="display:flex;justify-content:space-between;
                            align-items:flex-start;gap:1rem;">
                    <div style="flex:1;min-width:200px;">
                        <div style="font-size:.72rem;font-weight:700;color:#94a3b8;
                                    text-transform:uppercase;letter-spacing:.06em;
                                    margin-bottom:.4rem;">
                            {medal} Recommendation {rank}
                        </div>
                        <div style="font-size:1.05rem;font-weight:700;
                                    color:#1e293b;margin-bottom:.3rem;">
                            {rec_name}
                        </div>
                        <div style="font-size:.8rem;color:#64748b;">
                            {rec_brand} &middot; {rec_cat} &middot; {price_str} &middot; {rating_str}
                        </div>
                    </div>
                    <div style="text-align:center;padding:.5rem .9rem;
                                background:{color}22;border-radius:8px;
                                border:1px solid {color}55;min-width:110px;">
                        <div style="font-size:1.6rem;font-weight:800;color:{color};">
                            {conf_pct}%
                        </div>
                        <div style="font-size:.7rem;font-weight:600;color:{color};
                                    text-transform:uppercase;letter-spacing:.05em;">
                            {label}
                        </div>
                    </div>
                </div>
                <div style="margin-top:1rem;">
                    <div style="display:flex;justify-content:space-between;
                                font-size:.75rem;color:#94a3b8;margin-bottom:.35rem;">
                        <span>% Likely to be purchased together</span>
                        <span style="color:{color};font-weight:600;">{conf_pct}%</span>
                    </div>
                    <div style="background:#f1f5f9;border-radius:999px;height:8px;">
                        <div style="background:{color};border-radius:999px;
                                    height:8px;width:{conf_pct}%;"></div>
                    </div>
                </div>
                <div style="margin-top:.8rem;font-size:.72rem;color:#64748b;">
                    Association strength: &nbsp;
                    <span style="font-weight:700;color:#1e293b;">
                        {emoji} {strength}
                    </span>
                    <span style="color:#94a3b8;margin-left:.4rem;">
                        (based on {support:.1%} of all transactions)
                    </span>
                </div>
            </div>
            """

        st.markdown(cards_html, unsafe_allow_html=True)

    # ════════════════════════════════════════════════════════════════════════
    # TAB 2 — All rules overview
    # ════════════════════════════════════════════════════════════════════════
    with tab2:
        st.markdown('<div class="section-header">All Recommendation Rules</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="info-box">'
            '📅 These rules are updated automatically by the scheduled pipeline. '
            'Each row means: customers who bought the <b>Source Product</b> '
            'also tended to buy the <b>Recommended Product</b>.'
            '</div>',
            unsafe_allow_html=True,
        )

        # ── Filters ───────────────────────────────────────────────────────
        fc1, fc2 = st.columns(2)
        with fc1:
            min_likely = st.slider(
                "Show rules with % Likely above",
                0, 100, 0, 5, format="%d%%", key="browse_conf",
            )
        with fc2:
            strength_filter = st.selectbox(
                "Association Strength",
                ["All", "🔥 Very Strong", "✅ Strong", "👍 Moderate", "➖ Weak"],
                key="browse_strength",
            )

        df_browse = df_rules[df_rules["confidence"] >= min_likely / 100].copy()

        if strength_filter != "All":
            lift_ranges = {
                "🔥 Very Strong": (3.0, 9999),
                "✅ Strong":      (2.0, 3.0),
                "👍 Moderate":    (1.2, 2.0),
                "➖ Weak":        (0.0, 1.2),
            }
            lo, hi = lift_ranges[strength_filter]
            df_browse = df_browse[
                (df_browse["lift"] >= lo) & (df_browse["lift"] < hi)
            ]

        # Build display columns using the name fields from API
        df_browse = df_browse.copy()
        df_browse["Source Product"] = df_browse.apply(
            lambda r: r.get("source_item_name") or f"Product #{r['source_item_id']}", axis=1)
        df_browse["Recommended Product"] = df_browse.apply(
            lambda r: r.get("recommended_item_name") or f"Product #{r['recommended_item_id']}", axis=1)
        df_browse["% Likely"]           = df_browse["confidence"].map("{:.0%}".format)
        df_browse["How Often Together"] = df_browse["support"].map("{:.1%}".format)
        df_browse["Strength"] = df_browse["lift"].apply(
            lambda l: f"{strength_emoji(l)} {association_strength(l)}")

        st.dataframe(
            df_browse[["Source Product", "Recommended Product",
                        "% Likely", "How Often Together", "Strength"]],
            use_container_width=True,
            hide_index=True,
        )
        st.caption(f"Showing {len(df_browse):,} of {total_rules:,} rules")

        # ── Charts ────────────────────────────────────────────────────────
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-header">Visual Overview</div>', unsafe_allow_html=True)

        ch1, ch2 = st.columns(2)
        with ch1:
            st.markdown("**% Likely Distribution**")
            fig1 = px.histogram(
                df_rules, x="confidence", nbins=20,
                color_discrete_sequence=["#3b82f6"],
                labels={"confidence": "% Likely", "count": "Number of Rules"},
            )
            fig1.update_xaxes(tickformat=".0%")
            fig1.update_layout(
                plot_bgcolor="white", paper_bgcolor="white",
                margin=dict(l=0, r=0, t=10, b=0), height=280,
                font=dict(family="Inter", size=11),
                yaxis=dict(showgrid=True, gridcolor="#f1f5f9"),
                bargap=0.05,
            )
            st.plotly_chart(fig1, use_container_width=True)

        with ch2:
            st.markdown("**Association Strength Breakdown**")
            strength_counts = (
                df_rules["lift"]
                .apply(lambda l: f"{strength_emoji(l)} {association_strength(l)}")
                .value_counts()
                .reset_index()
            )
            strength_counts.columns = ["Strength", "Rules"]
            color_map = {
                "🔥 Very Strong": "#10b981",
                "✅ Strong":      "#3b82f6",
                "👍 Moderate":    "#f59e0b",
                "➖ Weak":        "#94a3b8",
            }
            fig2 = px.bar(
                strength_counts, x="Strength", y="Rules",
                color="Strength", color_discrete_map=color_map,
                text="Rules",
            )
            fig2.update_traces(textposition="outside", showlegend=False)
            fig2.update_layout(
                plot_bgcolor="white", paper_bgcolor="white",
                margin=dict(l=0, r=0, t=10, b=0), height=280,
                font=dict(family="Inter", size=11),
                yaxis=dict(showgrid=True, gridcolor="#f1f5f9"),
                xaxis_title="",
            )
            st.plotly_chart(fig2, use_container_width=True)

        st.markdown("**Most Frequently Recommended Products**")
        top_rec = (
            df_rules.groupby("recommended_item_id")
            .agg(times_recommended=("confidence", "count"),
                 avg_conf=("confidence", "mean"))
            .reset_index()
            .sort_values("times_recommended", ascending=False)
            .head(10)
        )
        top_rec["Product"] = top_rec["recommended_item_id"].apply(
            lambda pid: next(
                (r["recommended_item_name"] for r in raw_rules
                 if r["recommended_item_id"] == pid
                 and r.get("recommended_item_name")),
                f"Product #{pid}"
            )
        )
        top_rec["Avg % Likely"] = top_rec["avg_conf"].map("{:.0%}".format)

        fig3 = px.bar(
            top_rec.sort_values("times_recommended", ascending=True),
            x="times_recommended", y="Product", orientation="h",
            color="avg_conf",
            color_continuous_scale="Blues",
            labels={"times_recommended": "Times Recommended", "avg_conf": "Avg % Likely"},
            text="times_recommended",
        )
        fig3.update_traces(textposition="outside")
        fig3.update_layout(
            plot_bgcolor="white", paper_bgcolor="white",
            margin=dict(l=0, r=60, t=10, b=0), height=360,
            font=dict(family="Inter", size=11),
            coloraxis_showscale=False,
        )
        st.plotly_chart(fig3, use_container_width=True)