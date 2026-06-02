import streamlit as st


def apply_theme():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600&family=DM+Serif+Display&display=swap');

    /* ── ROOT & BASE ─────────────────────────────────────────────────── */
    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    /* Remove default Streamlit padding */
    .main .block-container {
        padding: 2rem 3rem 3rem 3rem;
        max-width: 1100px;
    }

    /* ── SIDEBAR ─────────────────────────────────────────────────────── */
    [data-testid="stSidebar"] {
        background-color: #0f1923;
        border-right: 1px solid #1e2d3d;
    }

    [data-testid="stSidebar"] * {
        color: #c9d6df !important;
    }

    [data-testid="stSidebar"] .stRadio label {
        font-size: 14px;
        font-weight: 400;
        padding: 8px 12px;
        border-radius: 6px;
        transition: background 0.2s;
        cursor: pointer;
    }

    [data-testid="stSidebar"] .stRadio label:hover {
        background: #1e2d3d;
    }

    /* Sidebar title */
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        font-family: 'DM Serif Display', serif !important;
        color: #ffffff !important;
        letter-spacing: 0.02em;
    }

    /* ── PAGE TITLES ─────────────────────────────────────────────────── */
    h1 {
        font-family: 'DM Serif Display', serif !important;
        font-size: 2rem !important;
        font-weight: 400 !important;
        color: light blue !important;
        letter-spacing: -0.01em;
        margin-bottom: 0.25rem !important;
    }

    h2, h3 {
        font-family: 'DM Sans', sans-serif !important;
        font-weight: 500 !important;
        color: #1a2940 !important;
    }

    /* ── METRIC CARDS ────────────────────────────────────────────────── */
    [data-testid="stMetric"] {
        background: #f5f7fa;
        border: 1px solid #e2e8f0;
        border-radius: 10px;
        padding: 1.2rem 1.5rem;
    }

    [data-testid="stMetricLabel"] {
        font-size: 12px !important;
        font-weight: 500 !important;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #64748b !important;
    }

    [data-testid="stMetricValue"] {
        font-size: 1.6rem !important;
        font-weight: 600 !important;
        color: #0f1923 !important;
    }

    /* ── FORM INPUTS ─────────────────────────────────────────────────── */
    input[type="text"],
    input[type="email"],
    input[type="number"],
    .stTextInput input,
    .stNumberInput input {
        border: 1px solid #d1d9e0 !important;
        border-radius: 8px !important;
        padding: 10px 14px !important;
        font-size: 14px !important;
        font-family: 'DM Sans', sans-serif !important;
        background: #ffffff !important;
        color: #0f1923 !important;
        transition: border-color 0.2s, box-shadow 0.2s;
    }

    input:focus {
        border-color: #185fa5 !important;
        box-shadow: 0 0 0 3px rgba(24, 95, 165, 0.12) !important;
        outline: none !important;
    }

    /* Input labels */
    .stTextInput label,
    .stNumberInput label,
    .stDateInput label,
    .stSelectbox label {
        font-size: 13px !important;
        font-weight: 500 !important;
        color: #374151 !important;
        margin-bottom: 4px !important;
    }

    /* ── BUTTONS ─────────────────────────────────────────────────────── */
    .stFormSubmitButton button,
    .stButton button {
        background-color: #0f1923 !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 10px 24px !important;
        font-size: 14px !important;
        font-weight: 500 !important;
        font-family: 'DM Sans', sans-serif !important;
        letter-spacing: 0.02em;
        transition: background 0.2s, transform 0.1s;
        cursor: pointer;
    }

    .stFormSubmitButton button:hover,
    .stButton button:hover {
        background-color: #185fa5 !important;
        transform: translateY(-1px);
    }

    .stFormSubmitButton button:active,
    .stButton button:active {
        transform: translateY(0px);
    }

    /* ── ALERTS & MESSAGES ───────────────────────────────────────────── */
    .stSuccess {
        background: #eaf3de !important;
        border: 1px solid #639922 !important;
        border-radius: 8px !important;
        color: #3b6d11 !important;
        font-size: 14px !important;
    }

    .stError {
        background: #fcebeb !important;
        border: 1px solid #e24b4a !important;
        border-radius: 8px !important;
        color: #a32d2d !important;
        font-size: 14px !important;
    }

    .stInfo {
        background: #e6f1fb !important;
        border: 1px solid #378add !important;
        border-radius: 8px !important;
        color: #185fa5 !important;
        font-size: 14px !important;
        font-family: 'DM Sans', sans-serif !important;
        line-height: 1.7 !important;
        white-space: pre-line !important;
    }

    .stWarning {
        background: #faeeda !important;
        border: 1px solid #ba7517 !important;
        border-radius: 8px !important;
        color: #854f0b !important;
        font-size: 14px !important;
    }

    /* ── DATAFRAME / TABLE ───────────────────────────────────────────── */
    [data-testid="stDataFrame"] {
        border: 1px solid #e2e8f0 !important;
        border-radius: 10px !important;
        overflow: hidden;
    }

    /* ── DIVIDERS ────────────────────────────────────────────────────── */
    hr {
        border: none !important;
        border-top: 1px solid #e2e8f0 !important;
        margin: 1.5rem 0 !important;
    }

    /* ── SELECTBOX ───────────────────────────────────────────────────── */
    .stSelectbox div[data-baseweb="select"] {
        border: 1px solid #d1d9e0 !important;
        border-radius: 8px !important;
        font-size: 14px !important;
    }

    /* ── DATE INPUT ──────────────────────────────────────────────────── */
    .stDateInput div[data-baseweb="input"] {
        border: 1px solid #d1d9e0 !important;
        border-radius: 8px !important;
    }

    /* ── CHECKBOX ────────────────────────────────────────────────────── */
    .stCheckbox label {
        font-size: 14px !important;
        color: #374151 !important;
    }

    /* ── SPINNER ─────────────────────────────────────────────────────── */
    .stSpinner {
        color: #185fa5 !important;
    }

    /* ── FORM CONTAINER ──────────────────────────────────────────────── */
    [data-testid="stForm"] {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1.5rem 2rem;
    }

    /* ── TOP HEADER BAR ──────────────────────────────────────────────── */
    header[data-testid="stHeader"] {
        background: #ffffff;
        border-bottom: 1px solid #e2e8f0;
    }

    /* Hide Streamlit default menu and footer */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    </style>
    """, unsafe_allow_html=True)


def page_header(title, subtitle=None):
    """Renders a clean page header with title and optional subtitle."""
    st.markdown(f"""
    <div style="margin-bottom: 1.5rem;">
        <h1 style="
            font-family: 'DM Serif Display', serif;
            font-size: 1.9rem;
            font-weight: 400;
            color: light blue;
            margin: 0 0 4px 0;
            letter-spacing: -0.01em;
        ">{title}</h1>
        {"" if not subtitle else f'<p style="font-size: 14px; color: #64748b; margin: 0;">{subtitle}</p>'}
    </div>
    <hr style="border: none; border-top: 1px solid #e2e8f0; margin: 0 0 1.5rem 0;">
    """, unsafe_allow_html=True)


def info_card(label, value):
    """Renders a single clean info card."""
    st.markdown(f"""
    <div style="
        background: #f5f7fa;
        border: 1px solid #e2e8f0;
        border-radius: 10px;
        padding: 1rem 1.25rem;
        margin-bottom: 8px;
    ">
        <p style="font-size: 11px; font-weight: 600; text-transform: uppercase;
                  letter-spacing: 0.08em; color: #64748b; margin: 0 0 4px 0;">{label}</p>
        <p style="font-size: 15px; font-weight: 500; color: #0f1923; margin: 0;">{value}</p>
    </div>
    """, unsafe_allow_html=True)