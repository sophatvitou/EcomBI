import streamlit as st
from PIL import Image

# ── Must be first Streamlit call ─────────────────────────────────────────────
st.set_page_config(
    page_title="E-Commerce Analytics Platform",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Hide Streamlit's auto-generated multi-page nav & default chrome ───────────
st.markdown("""
<style>

            /* ---- App Branding (Logo & Title) ---- */
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@700;900&display=swap');

.brand-box {
    padding: 0.5rem 0.5rem 0.8rem 0.5rem;
    text-align: center;
}

.brand-title {
    font-family: 'Outfit', 'Inter', sans-serif;
    font-size: 1.55rem;
    font-weight: 800;
    color: #f8fafc;
    letter-spacing: 0.04em;
    margin-bottom: 0.3rem;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.4rem; /* Space between icon and text */
}

/* The magic gradient for the second half of the word */
.brand-title span.accent {
    background: linear-gradient(90deg, #3b82f6 0%, #8b5cf6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.brand-icon {
    font-size: 1.2rem;
    color: #3b82f6;
    /* Optional pulse animation if you want it to feel "alive" */
    /* animation: pulse 2s infinite; */
}

.brand-subtitle {
    font-size: 0.65rem;
    color: #64748b;
    text-transform: uppercase;
    letter-spacing: 0.18em;
    font-weight: 600;
}

/* A divider that fades out at the edges instead of a harsh solid line */
.brand-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #1e3a5f, transparent);
    margin: 1.2rem 0 0.5rem 0;
}
            
/* Kill the auto multi-page nav */
[data-testid="stSidebarNav"] { display: none !important; }


/* ---- Google Font ---- */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* ---- Sidebar ---- */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
    border-right: 1px solid #1e3a5f;
}
[data-testid="stSidebar"] * { color: #e2e8f0 !important; }

/* ---- Main background ---- */
.main { background-color: #f8fafc; }
.block-container { padding: 2rem 2.5rem 3rem 2.5rem; }

/* ---- Metric cards ---- */
.metric-card {
    background: white;
    border-radius: 12px;
    padding: 1.4rem 1.6rem;
    box-shadow: 0 1px 3px rgba(0,0,0,.08);
    border-left: 4px solid #3b82f6;
    margin-bottom: 1rem;
}
.metric-card.green  { border-left-color: #10b981; }
.metric-card.purple { border-left-color: #8b5cf6; }
.metric-card.orange { border-left-color: #f59e0b; }
.metric-card.red    { border-left-color: #ef4444; }
.metric-label { font-size:.75rem; font-weight:600; color:#64748b; text-transform:uppercase; letter-spacing:.05em; margin-bottom:.3rem; }
.metric-value { font-size:1.9rem; font-weight:700; color:#0f172a; }
.metric-sub   { font-size:.8rem; color:#94a3b8; margin-top:.2rem; }

/* ---- Section headers ---- */
.section-header {
    font-size: 1.1rem; font-weight: 700; color: #1e293b;
    padding-bottom: .5rem; border-bottom: 2px solid #e2e8f0;
    margin-bottom: 1.2rem; margin-top: .5rem;
}

/* ---- Logo boxes ---- */
.logo-box {
    background: rgba(255,255,255,.05);
    border: 1.5px dashed #334155;
    border-radius: 10px;
    padding: .8rem .4rem;
    text-align: center;
    font-size: .6rem;
    font-weight: 600;
    letter-spacing: .05em;
    text-transform: uppercase;
    color: #475569 !important;
    line-height: 1.5;
}

/* ---- Sidebar nav buttons ---- */
/* ---- Base Shape for ALL Sidebar Buttons ---- */
[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    border-radius: 8px;
    padding: 0.6rem 1rem;
    font-size: 0.87rem;
    font-weight: 500;
    text-align: left;
    transition: all 0.2s ease-in-out;
    box-shadow: none !important;
    border: none !important;
    border-left: 3px solid transparent !important; /* Keeps spacing consistent when active border appears */
}

/* ----INACTIVE Buttons (The "Unselected" State) ---- */
[data-testid="stSidebar"] .stButton > button[kind="secondary"] {
    background: rgba(255, 255, 255, 0.03) !important; /* A very faint background so it doesn't look like bare text */
    color: #94a3b8 !important; /* Muted slate color */
}

/* ---- INACTIVE Buttons (Hover State) ---- */
[data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
    background: rgba(255, 255, 255, 0.08) !important; /* Slightly brighter background on hover */
    color: #f8fafc !important; /* Bright white text to show it's clickable */
    transform: translateX(2px); /* A tiny, subtle nudge to the right for a modern feel */
}

/* ---- ACTIVE Button (The "Selected" State) ---- */
[data-testid="stSidebar"] .stButton > button[kind="primary"],
[data-testid="stSidebar"] .stButton > button[kind="primary"]:hover {
    background: rgba(59, 130, 246, 0.18) !important;
    color: #93c5fd !important;
    border-left: 3px solid #3b82f6 !important;
}

/* ---- Info / rule bars ---- */
.info-box {
    background:#eff6ff; border:1px solid #bfdbfe;
    border-radius:8px; padding:.8rem 1rem;
    color:#1e40af; font-size:.85rem; margin-bottom:1rem;
}
.rule-bar-bg   { background:#e2e8f0; border-radius:999px; height:8px; width:100%; }
.rule-bar-fill { background:linear-gradient(90deg,#3b82f6,#8b5cf6); border-radius:999px; height:8px; }

/* ---- Rec card ---- */
.rec-card {
    background:white; border-radius:10px;
    padding:1rem 1.2rem; margin-bottom:.8rem;
    box-shadow:0 1px 3px rgba(0,0,0,.07);
    border:1px solid #e2e8f0;
}

/* ---- Page titles ---- */
.page-title { font-size:1.6rem; font-weight:700; color:#0f172a; margin-bottom:.2rem; }
.page-sub   { font-size:.9rem; color:#64748b; margin-bottom:1.6rem; }
            

</style>
""", unsafe_allow_html=True)

# ── Import views (not pages/) ─────────────────────────────────────────────────
import views.home            as home
import views.products        as products
import views.sales           as sales
import views.insights        as insights
import views.recommendations as recommendations

# ── Session state default ─────────────────────────────────────────────────────
if "page" not in st.session_state:
    st.session_state.page = "Home"

# ── Navigation config ─────────────────────────────────────────────────────────
NAV = [
    ("Home",                        "🏠", "Home"),
    ("Products",                    "📦", "Products"),
    ("Sales & Revenue",             "💰", "Sales"),
    ("Customer Insights",           "📊", "Insights"),
    ("Recommendations",             "🤖", "Recommendations"),
]

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    # ── Logo row ──────────────────────────────────────────────────────────────
    # We use a [1, 1.2] ratio to give the rectangular logo slightly more room 
    # so it balances visually with the circular logo. 
    # 'vertical_alignment="center"' ensures they line up perfectly in the middle.
    lc, rc = st.columns([1, 1.2], vertical_alignment="center")
    
    with lc:
        uni_logo = Image.open("assets/university_logo.png") # Update filename
        st.image(uni_logo, use_container_width=True)
        
    with rc:
        dept_logo = Image.open("assets/department_logo.png") # Update filename
        st.image(dept_logo, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── App branding ──────────────────────────────────────────────────────────
    st.markdown("""
    <div class="brand-box">
        <div class="brand-title">
            <span class="brand-icon">❖</span> ECOM<span class="accent">BI</span>
        </div>
        <div class="brand-subtitle">FP-Growth Analytics</div>
        <div class="brand-divider"></div>
    </div>
    """, unsafe_allow_html=True)

    # ── Nav label ─────────────────────────────────────────────────────────────
    st.markdown(
        '<div style="font-size:.6rem;font-weight:700;color:#334155;'
        'text-transform:uppercase;letter-spacing:.12em;padding:.2rem .4rem .4rem;">'
        'Navigation</div>',
        unsafe_allow_html=True,
    )

    # ── Nav buttons ───────────────────────────────────────────────────────────
    for label, icon, key in NAV:
        # Check if this button is the active page
        is_active = (st.session_state.page == key)
        
        if st.button(
            f"{icon}  {label}", 
            key=f"nav_{key}", 
            use_container_width=True,
            type="primary" if is_active else "secondary" # <--- The magic trick
        ):
            st.session_state.page = key
            st.rerun()

    st.sidebar.markdown(
        """
        <div style="position:fixed;bottom:1rem;left:0;width:270px;
                    text-align:center;font-size:.65rem;
                    color:#334155;line-height:1.7;padding:0 1rem;">
            <hr style="border-color:#1e3a5f;margin-bottom:.6rem;">
            E-Commerce Analytics Platform<br>
            <span style="color:#475569;">v1.0 · Powered by FP-Growth</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── Route to active page ──────────────────────────────────────────────────────
page = st.session_state.page

if page == "Home":
    home.render()
elif page == "Products":
    products.render()
elif page == "Sales":
    sales.render()
elif page == "Insights":
    insights.render()
elif page == "Recommendations":
    recommendations.render()