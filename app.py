"""
AI-Based Student Performance Prediction System — Modern Web Application

A comprehensive AI Student Performance Analytics Platform built with Streamlit,
Scikit-learn, Pandas, and Plotly.

Run with:
    python -m streamlit run app.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import sys
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go

# Add project root to sys.path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from src.utils import categorize_performance

# --- Page Config ---
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Session State Setup ---
if "entered" not in st.session_state:
    st.session_state.entered = False

if "active_page" not in st.session_state:
    st.session_state.active_page = "🏠 Dashboard"

if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []


# --- Helper for Plotly Dark Text Layout Formatting ---
def format_fig(fig, height=340, margin=None):
    if margin is None:
        margin = dict(t=30, b=40, l=50, r=30)
    layout_dict = dict(
        height=height,
        margin=margin,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#1E293B', family='Plus Jakarta Sans, sans-serif', size=12),
        xaxis=dict(
            title=dict(font=dict(color='#0F172A', size=12)),
            tickfont=dict(color='#334155', size=11),
            gridcolor='#E2E8F0',
            linecolor='#CBD5E1',
            zerolinecolor='#CBD5E1'
        ),
        yaxis=dict(
            title=dict(font=dict(color='#0F172A', size=12)),
            tickfont=dict(color='#334155', size=11),
            gridcolor='#E2E8F0',
            linecolor='#CBD5E1',
            zerolinecolor='#CBD5E1'
        ),
        legend=dict(font=dict(color='#1E293B', size=11)),
        coloraxis_colorbar=dict(
            title=dict(font=dict(color='#0F172A', size=12)),
            tickfont=dict(color='#334155', size=11)
        )
    )
    if hasattr(fig.layout, 'title') and fig.layout.title and getattr(fig.layout.title, 'text', None):
        layout_dict['title'] = dict(font=dict(color='#0F172A', size=14))
    fig.update_layout(**layout_dict)
    return fig


# --- Custom Styling ---
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&display=swap');

    /* Warm Ivory Theme Background */
    .stApp, section.main, .main {{
        background-color: #FAF6EE !important;
    }}

    /* Target specific content containers for font family */
    body, .stMarkdown, .stText, p, label, input, select, textarea,
    .kpi-card, .kpi-title, .kpi-value, .kpi-subtitle,
    div[data-testid="stRadio"] label, div[data-testid="stMarkdownContainer"] {{
        font-family: 'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
    }}

    /* Hide sidebar on welcome landing page */
    {"section[data-testid='stSidebar'] { display: none !important; }" if not st.session_state.entered else ""}

    /* Absolute override to preserve Streamlit Header & Sidebar Icons */
    button[data-testid="baseButton-header"] *,
    [data-testid="stSidebarCollapseButton"] *,
    [data-testid="stSidebarHeader"] *,
    [data-testid="stHeader"] *,
    .material-symbols-outlined, .material-icons {{
        font-family: 'Material Symbols Outlined', 'Material Icons', sans-serif !important;
    }}

    body, .stMarkdown p, .stMarkdown li, .stMarkdown span:not(.hero-badge):not(.badge-excellent):not(.badge-good):not(.badge-average):not(.badge-improvement) {{
        font-size: 0.95rem !important;
        line-height: 1.6 !important;
        letter-spacing: -0.01em !important;
        color: #334155 !important;
    }}

    /* Headings Sizing & Spacing - Force Dark Charcoal on Main Pages */
    h1:not(.hero-title), .stMarkdown h1:not(.hero-title) {{
        font-size: 2.1rem !important;
        font-weight: 800 !important;
        letter-spacing: -0.03em !important;
        line-height: 1.25 !important;
        color: #0F172A !important;
        margin-bottom: 0.4rem !important;
    }}
    
    h2:not(.hero-title), .stMarkdown h2 {{
        font-size: 1.55rem !important;
        font-weight: 700 !important;
        letter-spacing: -0.025em !important;
        color: #1E293B !important;
        margin-top: 1.3rem !important;
        margin-bottom: 0.6rem !important;
    }}
    
    h3:not(.hero-title), .stMarkdown h3 {{
        font-size: 1.25rem !important;
        font-weight: 700 !important;
        letter-spacing: -0.02em !important;
        color: #1E293B !important;
        margin-top: 1.1rem !important;
        margin-bottom: 0.5rem !important;
    }}

    /* Callout Alert Boxes (st.warning, st.info, st.success, st.error) - Force Dark Fonts */
    div[data-testid="stNotification"] *,
    div.stAlert *,
    [data-testid="stAlert"] *,
    .stAlert p, .stAlert span, .stAlert div {{
        color: #0F172A !important;
        font-weight: 600 !important;
    }}

    /* Streamlit Native Metric Cards & Labels - Force High Contrast Dark Colors */
    [data-testid="stMetricValue"], [data-testid="stMetricValue"] *, div[data-testid="stMetricValue"] span {{
        color: #0F172A !important;
        font-weight: 800 !important;
    }}

    [data-testid="stMetricLabel"], [data-testid="stMetricLabel"] *, div[data-testid="stMetricLabel"] label {{
        color: #475569 !important;
        font-weight: 700 !important;
        font-size: 0.9rem !important;
    }}

    [data-testid="stMetricDelta"], [data-testid="stMetricDelta"] * {{
        font-weight: 700 !important;
    }}

    [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] *, small {{
        color: #475569 !important;
        font-weight: 500 !important;
        font-size: 0.92rem !important;
    }}

    /* Input Labels, Sliders, Thumb Values, Min/Max Ticks, Tables & DataFrames */
    .stSlider label, .stTextInput label, .stSelectbox label, .stNumberInput label {{
        color: #0F172A !important;
        font-weight: 700 !important;
    }}

    /* Text Inputs & Selectboxes White Background + Dark Text Override */
    div[data-baseweb="input"],
    div[data-baseweb="input"] > div,
    div[data-testid="stTextInput"] input,
    .stTextInput input,
    .stNumberInput input {{
        background-color: #FFFFFF !important;
        color: #0F172A !important;
        font-weight: 700 !important;
        border-color: #CBD5E1 !important;
        border-radius: 8px !important;
    }}

    div[data-testid="stSlider"] *,
    div[data-testid="stSliderTickBarMin"],
    div[data-testid="stSliderTickBarMax"],
    div[data-testid="stSliderThumbValue"],
    .stSlider *,
    div[data-baseweb="select"] * {{
        color: #0F172A !important;
        font-weight: 600 !important;
    }}

    /* DataFrames & Tables Clean White Background, Light Borders + Dark Text Override */
    [data-testid="stDataFrame"], [data-testid="stTable"], .stDataFrame, .stTable, table {{
        background-color: #FFFFFF !important;
        border-radius: 8px !important;
        border: 1px solid #E2E8F0 !important;
    }}

    [data-testid="stDataFrame"] *, [data-testid="stTable"] *, .stDataFrame *, table * {{
        color: #0F172A !important;
        font-weight: 600 !important;
        border-color: #E2E8F0 !important;
    }}

    table th, [data-testid="stTable"] th, .stDataFrame th {{
        background-color: #F1F5F9 !important;
        color: #0F172A !important;
        font-weight: 800 !important;
        border: 1px solid #E2E8F0 !important;
    }}

    table td, [data-testid="stTable"] td, .stDataFrame td {{
        color: #0F172A !important;
        border: 1px solid #E2E8F0 !important;
    }}

    /* ONLY FOR WELCOME HERO BANNER (Light Text on Dark Container) */
    .hero-container {{
        background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%) !important;
        padding: 48px 40px !important;
        border-radius: 20px !important;
        text-align: center !important;
        margin-bottom: 32px !important;
        box-shadow: 0 10px 25px rgba(15, 23, 42, 0.2) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
    }}

    .hero-container .hero-title, .hero-title {{
        color: #FFFFFF !important;
        font-size: 2.5rem !important;
        font-weight: 800 !important;
        letter-spacing: 0.08em !important;
        margin-top: 16px !important;
        margin-bottom: 22px !important;
        text-shadow: 0 2px 4px rgba(0,0,0,0.3) !important;
    }}

    .hero-container .hero-subtitle, .hero-subtitle {{
        color: #F1F5F9 !important;
        font-size: 1.15rem !important;
        line-height: 1.6 !important;
        max-width: 780px !important;
        margin: 0 auto 20px auto !important;
    }}

    .hero-container .hero-badge, .hero-badge {{
        background: rgba(255, 255, 255, 0.18) !important;
        color: #FFFFFF !important;
        padding: 8px 16px !important;
        border-radius: 20px !important;
        font-size: 0.9rem !important;
        font-weight: 700 !important;
        margin: 0 6px !important;
        display: inline-block !important;
        border: 1px solid rgba(255, 255, 255, 0.25) !important;
    }}

    /* Card Container */
    .css-card {{
        background-color: #FFFFFF;
        border-radius: 12px;
        padding: 24px;
        box-shadow: 0 4px 14px -2px rgba(30, 41, 59, 0.05);
        border: 1px solid #EAE0D0;
        margin-bottom: 20px;
    }}
    
    /* KPI Metric Card - Equal Height & Flex Alignment */
    .kpi-card {{
        background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%);
        border-radius: 12px;
        padding: 16px 18px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 6px 14px -3px rgba(0, 0, 0, 0.15);
        text-align: left;
        height: 130px !important;
        min-height: 130px !important;
        max-height: 130px !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: space-between !important;
        box-sizing: border-box !important;
        margin-bottom: 0px !important;
    }}
    .kpi-title {{
        color: #94A3B8 !important;
        font-size: 0.78rem !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.05em !important;
        line-height: 1.2 !important;
    }}
    .kpi-value {{
        color: #F8FAFC !important;
        font-size: 1.65rem !important;
        font-weight: 800 !important;
        letter-spacing: -0.025em !important;
        line-height: 1.15 !important;
        white-space: nowrap !important;
        overflow: hidden !important;
        text-overflow: ellipsis !important;
    }}
    .kpi-subtitle {{
        color: #34D399 !important;
        font-size: 0.8rem !important;
        font-weight: 600 !important;
        line-height: 1.2 !important;
    }}

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {{
        background-color: #161D24 !important;
        padding-top: 1.0rem !important;
    }}
    section[data-testid="stSidebar"] * {{
        color: #F8FAFC !important;
    }}
    section[data-testid="stSidebar"] .stRadio label {{
        color: #E2E8F0 !important;
        font-size: 0.88rem !important;
        font-weight: 600 !important;
        padding: 4px 8px !important;
        margin-bottom: 2px !important;
        border-radius: 6px !important;
    }}
    section[data-testid="stSidebar"] div[data-testid="stRadio"] > div {{
        gap: 2px !important;
    }}
    section[data-testid="stSidebar"] .stButton > button {{
        background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%) !important;
        color: #F8FAFC !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        font-size: 0.88rem !important;
        font-weight: 700 !important;
        padding: 10px 16px !important;
        border-radius: 8px !important;
        margin-top: 10px !important;
    }}
    section[data-testid="stSidebar"] .stButton > button:hover {{
        background: #2563EB !important;
        color: #FFFFFF !important;
        border-color: #3B82F6 !important;
    }}

    /* Category Badges */
    .badge-excellent {{
        background-color: #065F46;
        color: #D1FAE5 !important;
        padding: 5px 14px;
        border-radius: 18px;
        font-size: 0.9rem;
        font-weight: 700;
        letter-spacing: 0.01em;
        display: inline-block;
    }}
    .badge-good {{
        background-color: #1E40AF;
        color: #DBEAFE !important;
        padding: 5px 14px;
        border-radius: 18px;
        font-size: 0.9rem;
        font-weight: 700;
        letter-spacing: 0.01em;
        display: inline-block;
    }}
    .badge-average {{
        background-color: #92400E;
        color: #FEF3C7 !important;
        padding: 5px 14px;
        border-radius: 18px;
        font-size: 0.9rem;
        font-weight: 700;
        letter-spacing: 0.01em;
        display: inline-block;
    }}
    .badge-improvement {{
        background-color: #991B1B;
        color: #FEE2E2 !important;
        padding: 5px 14px;
        border-radius: 18px;
        font-size: 0.9rem;
        font-weight: 700;
        letter-spacing: 0.01em;
        display: inline-block;
    }}

    /* Form Controls */
    .stSlider > label, .stTextInput > label {{
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        margin-bottom: 4px !important;
        color: #1E293B !important;
    }}

    /* Button Styling */
    .stButton > button {{
        font-size: 1.05rem !important;
        font-weight: 700 !important;
        padding: 12px 26px !important;
        border-radius: 10px !important;
    }}

    /* Status Indicator */
    .status-box {{
        background-color: #1E293B;
        border-radius: 8px;
        padding: 12px 14px;
        border: 1px solid rgba(255, 255, 255, 0.12);
        margin-top: 16px;
    }}

    /* Hide raw icon header glitch */
    [data-testid="stSidebarCollapseButton"],
    [data-testid="stSidebarHeader"],
    button[data-testid="baseButton-header"] {{
        display: none !important;
    }}
</style>
""", unsafe_allow_html=True)

# --- Data & Model Loaders ---
@st.cache_resource
def load_trained_model():
    path = os.path.join(BASE_DIR, "models", "best_student_performance_model.pkl")
    if os.path.exists(path):
        return joblib.load(path)
    return None

@st.cache_data
def load_dataset():
    path = os.path.join(BASE_DIR, "dataset", "student_performance.csv")
    if os.path.exists(path):
        df = pd.read_csv(path)
        return df.drop_duplicates().reset_index(drop=True)
    return None

@st.cache_data
def load_model_comparison():
    path = os.path.join(BASE_DIR, "results", "model_comparison.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    return None

@st.cache_data
def load_feature_importance():
    path = os.path.join(BASE_DIR, "results", "feature_importance.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    return None

# Load Resources
model = load_trained_model()
df_data = load_dataset()
df_metrics = load_model_comparison()
df_importance = load_feature_importance()


# ==========================================
# 1. WELCOME LANDING PAGE (BEFORE ENTERING)
# ==========================================
if not st.session_state.entered:
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Hero Card
    st.markdown("""
    <div class="hero-container">
        <div style="font-size: 3.5rem; margin-bottom: 12px;">🎓</div>
        <div class="hero-title">
            STUDENT PERFORMANCE PREDICTOR
        </div>
        <div class="hero-subtitle">
            An Advanced AI & Machine Learning Platform for Academic Readiness Estimation, Performance Analytics, and Data-Driven Educational Intervention.
        </div>
        <div style="margin-top: 20px;">
            <span class="hero-badge">📊 500 Student Records</span>
            <span class="hero-badge">🤖 0.6915 R² Accuracy</span>
            <span class="hero-badge">⚡ Real-Time Predictions</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Enter Dashboard Button
    col_c1, col_c2, col_c3 = st.columns([1, 1.4, 1])
    with col_c2:
        if st.button("🚀 ENTER DASHBOARD", type="primary", use_container_width=True):
            st.session_state.entered = True
            st.session_state.active_page = "🏠 Dashboard"
            st.session_state.nav_radio = "🏠 Dashboard"
            st.rerun()
            
    st.markdown("<br><hr><br>", unsafe_allow_html=True)
    st.subheader("💡 Core Platform Features")
    
    col_f1, col_f2, col_f3 = st.columns(3)
    with col_f1:
        st.markdown("""
        <div class="css-card">
            <h3 style="margin-top:0;">🏠 Executive Dashboard</h3>
            <p>Institutional population KPIs, performance category breakdown, and key feature importance rankings.</p>
        </div>
        """, unsafe_allow_html=True)
    with col_f2:
        st.markdown("""
        <div class="css-card">
            <h3 style="margin-top:0;">🔮 Score Predictor</h3>
            <p>Input attendance, study hours, and test marks to generate instant ML performance predictions and scenario simulations.</p>
        </div>
        """, unsafe_allow_html=True)
    with col_f3:
        st.markdown("""
        <div class="css-card">
            <h3 style="margin-top:0;">📊 Student Analytics</h3>
            <p>Explore score distribution histograms, indicator correlation scatter plots, and model benchmark comparisons.</p>
        </div>
        """, unsafe_allow_html=True)
        
    st.stop()


# ==========================================
# 2. MAIN APPLICATION INTERFACE (ENTERED)
# ==========================================

pages_list = [
    "🏠 Dashboard",
    "🔮 Predict Performance",
    "📊 Student Analytics",
    "🤖 Model Performance",
    "🧠 Feature Insights",
    "📋 Prediction History",
    "ℹ️ About Project"
]

if st.session_state.active_page not in pages_list:
    st.session_state.active_page = "🏠 Dashboard"

if "nav_radio" not in st.session_state or st.session_state.nav_radio not in pages_list:
    st.session_state.nav_radio = st.session_state.active_page

# --- Sidebar Navigation ---
with st.sidebar:
    st.markdown("<h3 style='font-size: 1.15rem; font-weight: 800; letter-spacing: 0.02em; color: #FFFFFF !important; margin-bottom: 6px;'>🎓 STUDENT PERFORMANCE PREDICTOR</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94A3B8 !important; font-size: 0.85rem; margin-top: -5px;'>Academic Performance Intelligence</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    selected_page = st.radio(
        "Navigation",
        options=pages_list,
        label_visibility="collapsed",
        key="nav_radio"
    )
    st.session_state.active_page = selected_page
    
    st.markdown("<br><hr>", unsafe_allow_html=True)
    if st.button("👋 Return to Welcome Page", use_container_width=True, key="btn_return_welcome"):
        st.session_state.entered = False
        st.session_state.active_page = "🏠 Dashboard"
        st.session_state.nav_radio = "🏠 Dashboard"
        st.rerun()

page = st.session_state.active_page


# ==========================================
# PHASE 5 — DASHBOARD PAGE
# ==========================================
if page == "🏠 Dashboard":
    st.title("AI-Based Student Performance Prediction")
    st.caption("Machine-learning powered academic performance analysis and prediction platform.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # KPI Metrics
    c1, c2, c3, c4 = st.columns(4)
    
    total_students = len(df_data) if df_data is not None else 500
    avg_score = df_data['Final_Score'].mean() if df_data is not None and 'Final_Score' in df_data else 60.42
    
    best_model_name = "Linear Regression"
    r2_val = 0.6915
    if df_metrics is not None:
        best_row = df_metrics.sort_values(by='R2_Score', ascending=False).iloc[0]
        best_model_name = best_row['Model']
        r2_val = best_row['R2_Score']
        
    with c1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Students</div>
            <div class="kpi-value">{total_students}</div>
            <div class="kpi-subtitle">Dataset Population</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Avg Final Score</div>
            <div class="kpi-value">{avg_score:.1f}%</div>
            <div class="kpi-subtitle">Institutional Mean</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Best Model</div>
            <div class="kpi-value">{best_model_name}</div>
            <div class="kpi-subtitle">Highest Accuracy</div>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">R² Score</div>
            <div class="kpi-value">{r2_val:.4f}</div>
            <div class="kpi-subtitle">Variance Explained</div>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    col_chart1, col_chart2 = st.columns([1, 1])
    
    with col_chart1:
        st.subheader("📊 Student Performance Overview")
        if df_data is not None and 'Final_Score' in df_data:
            categories = df_data['Final_Score'].apply(categorize_performance).value_counts().reset_index()
            categories.columns = ['Category', 'Count']
            
            fig = px.pie(
                categories, 
                values='Count', 
                names='Category', 
                hole=0.45,
                color='Category',
                color_discrete_map={
                    "Excellent": "#10B981",
                    "Good": "#3B82F6",
                    "Average": "#F59E0B",
                    "Needs Improvement": "#EF4444"
                }
            )
            fig.update_traces(textinfo='percent', textposition='inside', insidetextfont=dict(color='#FFFFFF', size=13))
            fig.update_layout(showlegend=True, legend=dict(orientation='h', yanchor='top', y=-0.05, xanchor='center', x=0.5))
            fig = format_fig(fig, 350, margin=dict(t=20, b=60, l=20, r=20))
            st.plotly_chart(fig, use_container_width=True)
            
    with col_chart2:
        st.subheader("🧠 Key Performance Factors")
        if df_importance is not None:
            fig_imp = px.bar(
                df_importance,
                x='Importance',
                y='Feature',
                orientation='h',
                color='Importance',
                color_continuous_scale='Viridis'
            )
            fig_imp.update_layout(yaxis={'categoryorder':'total ascending'}, coloraxis_showscale=False)
            fig_imp = format_fig(fig_imp, 350, margin=dict(t=20, b=30, l=160, r=30))
            st.plotly_chart(fig_imp, use_container_width=True)


# ==========================================
# PHASE 6, 7, 8, 9, 10 — PREDICT PERFORMANCE
# ==========================================
elif page == "🔮 Predict Performance":
    st.title("Predict Student Performance")
    st.caption("Enter academic indicators to estimate expected final performance using the trained model.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    with st.container():
        st.subheader("📋 Student Information & Inputs")
        
        student_id = st.text_input("Student ID (Metadata Only)", value="STU0101", help="Used for tracking only. Excluded from machine learning features.")
        
        col_in1, col_in2 = st.columns(2)
        
        with col_in1:
            attendance = st.slider("Attendance (%)", min_value=0, max_value=100, value=85, step=1)
            study_hours = st.slider("Study Hours per Week", min_value=0, max_value=50, value=12, step=1)
            previous_score = st.slider("Previous Academic Score (%)", min_value=0, max_value=100, value=78, step=1)
            
        with col_in2:
            assignment = st.slider("Assignment Performance (%)", min_value=0, max_value=100, value=82, step=1)
            internal = st.slider("Internal Assessment (%)", min_value=0, max_value=100, value=75, step=1)
            participation = st.slider("Participation (%)", min_value=0, max_value=100, value=80, step=1)
            
        st.markdown("<br>", unsafe_allow_html=True)
        predict_btn = st.button("🔮 Predict Performance", type="primary", use_container_width=True)

    if predict_btn or "last_prediction" in st.session_state:
        if predict_btn:
            feature_order = [
                "Attendance", "Study_Hours", "Previous_Score",
                "Assignment_Performance", "Internal_Assessment", "Participation"
            ]
            
            inputs_dict = {
                "Attendance": attendance,
                "Study_Hours": study_hours,
                "Previous_Score": previous_score,
                "Assignment_Performance": assignment,
                "Internal_Assessment": internal,
                "Participation": participation
            }
            
            features_df = pd.DataFrame([[inputs_dict[f] for f in feature_order]], columns=feature_order)
            
            raw_pred = model.predict(features_df)[0]
            pred_score = round(float(max(0, min(100, raw_pred))), 2)
            category = categorize_performance(pred_score)
            
            history_entry = {
                "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Student ID": student_id,
                "Attendance": attendance,
                "Study Hours": study_hours,
                "Previous Score": previous_score,
                "Assignment": assignment,
                "Internal Assessment": internal,
                "Participation": participation,
                "Predicted Score": pred_score,
                "Category": category
            }
            st.session_state.prediction_history.append(history_entry)
            st.session_state.last_prediction = history_entry
            
        last_pred = st.session_state.last_prediction
        pred_score = last_pred["Predicted Score"]
        category = last_pred["Category"]
        
        st.markdown("<br><hr><br>", unsafe_allow_html=True)
        
        st.subheader("🎯 Prediction Result")
        res_col1, res_col2 = st.columns([1, 1])
        
        badge_class = {
            "Excellent": "badge-excellent",
            "Good": "badge-good",
            "Average": "badge-average",
            "Needs Improvement": "badge-improvement"
        }.get(category, "badge-average")
        
        with res_col1:
            st.markdown(f"""
            <div class="kpi-card" style="text-align: center; padding: 24px; height: 220px !important; max-height: 220px !important;">
                <div style="font-size: 0.85rem; color: #94A3B8; font-weight: 600;">PREDICTED FINAL SCORE</div>
                <div style="font-size: 3.2rem; font-weight: 800; color: #F8FAFC; margin: 10px 0;">{pred_score:.2f}%</div>
                <div>
                    <span class="{badge_class}">{category}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
        with res_col2:
            fig_gauge = go.Figure(go.Indicator(
                mode = "gauge+number",
                value = pred_score,
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "Academic Readiness Gauge", 'font': {'size': 14, 'color': '#0F172A'}},
                number = {'font': {'color': '#0F172A', 'size': 36}},
                gauge = {
                    'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': '#334155', 'tickfont': {'color': '#0F172A', 'size': 11}},
                    'bar': {'color': "#1E293B"},
                    'steps': [
                        {'range': [0, 50], 'color': "#FEE2E2"},
                        {'range': [50, 70], 'color': "#FEF3C7"},
                        {'range': [70, 85], 'color': "#DBEAFE"},
                        {'range': [85, 100], 'color': "#D1FAE5"}
                    ]
                }
            ))
            fig_gauge.update_layout(height=220, margin=dict(t=30, b=10, l=30, r=30), paper_bgcolor='rgba(0,0,0,0)', font=dict(color='#0F172A'))
            st.plotly_chart(fig_gauge, use_container_width=True)
            
        col_sum, col_ins = st.columns([1, 1])
        
        with col_sum:
            st.subheader("📋 Input Summary")
            sum_df = pd.DataFrame({
                "Parameter": ["Attendance", "Study Hours / Week", "Previous Score", "Assignment Performance", "Internal Assessment", "Participation"],
                "Entered Value": [f"{last_pred['Attendance']}%", f"{last_pred['Study Hours']} hrs", f"{last_pred['Previous Score']}%", f"{last_pred['Assignment']}%", f"{last_pred['Internal Assessment']}%", f"{last_pred['Participation']}%"]
            })
            st.table(sum_df)
            
        with col_ins:
            st.subheader("💡 Performance Insights")
            insights = []
            if last_pred['Attendance'] >= 85:
                insights.append("✅ **Strong Attendance:** Regular attendance correlates strongly with score consistency.")
            elif last_pred['Attendance'] < 70:
                insights.append("⚠️ **Low Attendance:** Raising attendance above 85% is recommended.")
                
            if last_pred['Study Hours'] >= 15:
                insights.append("✅ **Dedicated Study Hours:** High study commitment supports domain retention.")
            elif last_pred['Study Hours'] < 8:
                insights.append("⚠️ **Limited Study Hours:** Allocating 10+ hours weekly is advised.")
                
            if last_pred['Previous Score'] >= 75:
                insights.append("✅ **Solid Foundation:** Strong prior score provides a resilient baseline.")
            else:
                insights.append("ℹ️ **Foundational Review:** Remedial practice recommended.")
                
            for ins in insights:
                st.markdown(f"- {ins}")
                
        st.markdown("<br><hr><br>", unsafe_allow_html=True)
        st.subheader("🧪 What-If Scenario Analysis")
        st.caption("Simulate how adjusting study habits and attendance impacts predicted score using the trained model.")
        
        col_w1, col_w2 = st.columns(2)
        with col_w1:
            delta_study = st.slider("Simulate Additional Study Hours", min_value=0, max_value=20, value=5, step=1)
        with col_w2:
            delta_att = st.slider("Simulate Attendance Increase (%)", min_value=0, max_value=30, value=10, step=1)
            
        sim_att = min(100, last_pred['Attendance'] + delta_att)
        sim_study = min(50, last_pred['Study Hours'] + delta_study)
        
        sim_features = pd.DataFrame([[
            sim_att, sim_study, last_pred['Previous Score'],
            last_pred['Assignment'], last_pred['Internal Assessment'], last_pred['Participation']
        ]], columns=["Attendance", "Study_Hours", "Previous_Score", "Assignment_Performance", "Internal_Assessment", "Participation"])
        
        sim_pred = round(float(max(0, min(100, model.predict(sim_features)[0]))), 2)
        diff = sim_pred - pred_score
        
        c_sim1, c_sim2, c_sim3 = st.columns(3)
        with c_sim1:
            st.metric("Current Prediction", f"{pred_score:.2f}%")
        with c_sim2:
            st.metric("Simulated Scenario", f"{sim_pred:.2f}%")
        with c_sim3:
            st.metric("Expected Score Increase", f"{diff:+.2f} pts", delta=f"{diff:+.2f} pts")


# ==========================================
# PHASE 11 — STUDENT ANALYTICS PAGE
# ==========================================
elif page == "📊 Student Analytics":
    st.title("Student Dataset Analytics")
    st.caption("Comprehensive data-driven breakdown of historical student records.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if df_data is not None:
        c1, c2, c3, c4, c5 = st.columns(5)
        with c1:
            st.metric("Total Students", len(df_data))
        with c2:
            st.metric("Avg Attendance", f"{df_data['Attendance'].mean():.1f}%")
        with c3:
            st.metric("Avg Study Hours", f"{df_data['Study_Hours'].mean():.1f} hrs")
        with c4:
            st.metric("Avg Prev Score", f"{df_data['Previous_Score'].mean():.1f}%")
        with c5:
            st.metric("Avg Final Score", f"{df_data['Final_Score'].mean():.1f}%")
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        col_a1, col_a2 = st.columns(2)
        
        with col_a1:
            st.subheader("1. Final Score Distribution")
            fig_hist = px.histogram(df_data, x="Final_Score", nbins=25, marginal="box", color_discrete_sequence=['#3B82F6'])
            fig_hist = format_fig(fig_hist, 320)
            st.plotly_chart(fig_hist, use_container_width=True)
            
        with col_a2:
            st.subheader("2. Study Hours vs Final Score")
            fig_scatter1 = px.scatter(df_data, x="Study_Hours", y="Final_Score", color_discrete_sequence=['#10B981'])
            fig_scatter1 = format_fig(fig_scatter1, 320)
            st.plotly_chart(fig_scatter1, use_container_width=True)
            
        col_a3, col_a4 = st.columns(2)
        with col_a3:
            st.subheader("3. Attendance vs Final Score")
            fig_scatter2 = px.scatter(df_data, x="Attendance", y="Final_Score", color_discrete_sequence=['#8B5CF6'])
            fig_scatter2 = format_fig(fig_scatter2, 320)
            st.plotly_chart(fig_scatter2, use_container_width=True)
            
        with col_a4:
            st.subheader("4. Previous Score vs Final Score")
            fig_scatter3 = px.scatter(df_data, x="Previous_Score", y="Final_Score", color_discrete_sequence=['#F59E0B'])
            fig_scatter3 = format_fig(fig_scatter3, 320)
            st.plotly_chart(fig_scatter3, use_container_width=True)
            
        col_a5, col_a6 = st.columns(2)
        with col_a5:
            st.subheader("5. Assignment Performance vs Final Score")
            fig_scatter4 = px.scatter(df_data, x="Assignment_Performance", y="Final_Score", color_discrete_sequence=['#EC4899'])
            fig_scatter4 = format_fig(fig_scatter4, 320)
            st.plotly_chart(fig_scatter4, use_container_width=True)
            
        with col_a6:
            st.subheader("6. Internal Assessment vs Final Score")
            fig_scatter5 = px.scatter(df_data, x="Internal_Assessment", y="Final_Score", color_discrete_sequence=['#6366F1'])
            fig_scatter5 = format_fig(fig_scatter5, 320)
            st.plotly_chart(fig_scatter5, use_container_width=True)


# ==========================================
# PHASE 12 — MODEL PERFORMANCE PAGE
# ==========================================
elif page == "🤖 Model Performance":
    st.title("Machine Learning Model Performance")
    st.caption("Empirical evaluation metrics and actual performance comparison of trained algorithms.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if df_metrics is not None:
        st.subheader("📊 Comparative Metrics Summary")
        df_metrics_rounded = df_metrics.copy()
        for c in ['MAE', 'MSE', 'RMSE', 'R2_Score']:
            if c in df_metrics_rounded.columns:
                df_metrics_rounded[c] = df_metrics_rounded[c].round(4)
                
        styled_metrics = df_metrics_rounded.style.hide(axis="index").set_properties(**{
            'background-color': '#FFFFFF',
            'color': '#0F172A',
            'font-weight': '700',
            'border-color': '#E2E8F0'
        }).set_table_styles([
            {'selector': 'th', 'props': [('background-color', '#F1F5F9'), ('color', '#0F172A'), ('font-weight', '800'), ('border', '1px solid #E2E8F0')]},
            {'selector': 'td', 'props': [('border', '1px solid #E2E8F0')]}
        ]).highlight_max(subset=['R2_Score'], color='#D1FAE5').highlight_min(subset=['RMSE', 'MAE'], color='#DBEAFE')
        
        st.table(styled_metrics)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col_m1, col_m2 = st.columns(2)
        with col_m1:
            st.subheader("R² Score Comparison")
            fig_r2 = px.bar(df_metrics, x="Model", y="R2_Score", color="Model", color_discrete_sequence=px.colors.qualitative.Pastel)
            fig_r2.update_layout(showlegend=False)
            fig_r2 = format_fig(fig_r2, 300)
            st.plotly_chart(fig_r2, use_container_width=True)
            
        with col_m2:
            st.subheader("RMSE Error Comparison (Lower is Better)")
            fig_rmse = px.bar(df_metrics, x="Model", y="RMSE", color="Model", color_discrete_sequence=px.colors.qualitative.Safe)
            fig_rmse.update_layout(showlegend=False)
            fig_rmse = format_fig(fig_rmse, 300)
            st.plotly_chart(fig_rmse, use_container_width=True)
            
        st.markdown("<br>", unsafe_allow_html=True)
        st.subheader("🎯 Actual vs. Predicted (Best Model: Linear Regression)")
        
        path_pred = os.path.join(BASE_DIR, "results", "predictions.csv")
        if os.path.exists(path_pred):
            df_preds = pd.read_csv(path_pred)
            fig_act_pred = px.scatter(df_preds, x="Actual_Final_Score", y="Predicted_Final_Score", opacity=0.75, color_discrete_sequence=['#2563EB'], labels={"Actual_Final_Score": "Actual Final Score", "Predicted_Final_Score": "Predicted Final Score"})
            fig_act_pred.add_shape(type="line", x0=df_preds['Actual_Final_Score'].min(), y0=df_preds['Actual_Final_Score'].min(), x1=df_preds['Actual_Final_Score'].max(), y1=df_preds['Actual_Final_Score'].max(), line=dict(color="Red", dash="dash"))
            fig_act_pred = format_fig(fig_act_pred, 400)
            st.plotly_chart(fig_act_pred, use_container_width=True)


# ==========================================
# PHASE 13 — FEATURE INSIGHTS PAGE
# ==========================================
elif page == "🧠 Feature Insights":
    st.title("Feature Importance Insights")
    st.caption("Random Forest relative feature importance ranking and relative decision contribution.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if df_importance is not None:
        col_fi1, col_fi2 = st.columns([1.2, 1])
        
        with col_fi1:
            st.subheader("Feature Relative Contribution")
            fig_fi = px.bar(
                df_importance, 
                x="Importance", 
                y="Feature", 
                orientation="h",
                color="Importance",
                color_continuous_scale="Blues"
            )
            fig_fi.update_layout(yaxis={'categoryorder':'total ascending'}, coloraxis_showscale=True)
            fig_fi = format_fig(fig_fi, 360, margin=dict(t=20, b=30, l=160, r=30))
            st.plotly_chart(fig_fi, use_container_width=True)
            
        with col_fi2:
            st.subheader("Ranked Importance Table")
            df_imp_display = df_importance.copy()
            df_imp_display['Contribution (%)'] = (df_imp_display['Importance'] * 100).round(2).astype(str) + "%"
            st.table(df_imp_display[['Feature', 'Contribution (%)']])
            
        st.info("💡 **Technical Note:** Feature importance represents the relative contribution of each attribute to the Random Forest model's split decisions during training. It reflects predictive association, not direct causality.")


# ==========================================
# PHASE 14 — PREDICTION HISTORY PAGE
# ==========================================
elif page == "📋 Prediction History":
    st.title("Session Prediction History")
    st.caption("Log of predictions generated during the current active session.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if len(st.session_state.prediction_history) > 0:
        history_df = pd.DataFrame(st.session_state.prediction_history)
        st.table(history_df)
        
        col_h1, col_h2 = st.columns(2)
        with col_h1:
            csv = history_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Prediction History (CSV)",
                data=csv,
                file_name=f"student_predictions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        with col_h2:
            if st.button("🗑️ Clear Session History"):
                st.session_state.prediction_history = []
                st.rerun()
    else:
        st.warning("No predictions made in the current session yet. Navigate to 'Predict Performance' to run predictions.")


# ==========================================
# PHASE 15 — ABOUT PAGE
# ==========================================
elif page == "ℹ️ About Project":
    st.title("About the Project")
    st.caption("AI-Based Student Performance Prediction System — B.Tech CSE Minor Project")
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
    ### Project Objective
    Develop an end-to-end Machine Learning system that predicts a student's final academic performance based on measurable academic indicators, enabling educators to provide early intervention and data-driven academic support.
    
    ---
    
    ### Technologies Used
    - **Language:** Python 3.x
    - **Data Processing:** Pandas, NumPy
    - **Machine Learning:** Scikit-learn (Linear Regression, Decision Tree, Random Forest)
    - **Visualization:** Plotly, Matplotlib, Seaborn
    - **Web Framework:** Streamlit
    - **Model Serialization:** Joblib
    
    ---
    
    ### ML Execution Pipeline
    """)
    
    pipeline_img_path = os.path.join(BASE_DIR, "results", "figures", "ml_execution_pipeline.png")
    if os.path.exists(pipeline_img_path):
        st.image(pipeline_img_path, use_container_width=True)
    
    st.markdown("""
    ---
    
    ### Dataset Indicators
    1. **Attendance (%)** — Class attendance percentage
    2. **Study Hours** — Weekly study hours
    3. **Previous Score (%)** — Prior academic performance baseline
    4. **Assignment Performance (%)** — Continuous internal coursework evaluation
    5. **Internal Assessment (%)** — Mid-term test performance
    6. **Participation (%)** — In-class engagement score
    
    ---
    
    ### Limitations and Scope
    - Trained on synthetic student data (500 records) to simulate institutional trends.
    - Excludes non-academic factors such as health or socioeconomic variables.
    """)


