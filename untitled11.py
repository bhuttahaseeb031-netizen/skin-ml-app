import os
import time
from datetime import datetime
import numpy as np
import streamlit as st
from PIL import Image, ImageStat
from fpdf import FPDF

# ------------------------------------------------------------------
# 1. Page Configuration
# ------------------------------------------------------------------
st.set_page_config(
    page_title="DermaAI Studio — Skin Cancer Triage",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ------------------------------------------------------------------
# 2. Modern Dark Glassmorphism CSS
# ------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, .stApp {
        font-family: 'Plus Jakarta Sans', sans-serif;
        background:
            radial-gradient(circle at 12% 10%, rgba(6, 182, 212, 0.18), transparent 36%),
            radial-gradient(circle at 88% 18%, rgba(16, 185, 129, 0.16), transparent 38%),
            radial-gradient(circle at 50% 100%, rgba(99, 102, 241, 0.14), transparent 45%),
            #050914;
        color: #f1f5f9;
    }

    header[data-testid="stHeader"] {
        background: rgba(5, 9, 20, 0.65);
        backdrop-filter: blur(12px);
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #091124 0%, #060b18 100%);
        border-right: 1px solid rgba(56, 189, 248, 0.22);
    }

    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] li,
    section[data-testid="stSidebar"] .stCaption {
        color: #f8fafc !important;
    }

    section[data-testid="stSidebar"] input,
    section[data-testid="stSidebar"] select {
        background-color: #f8fafc !important;
        color: #091124 !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
        border: 1px solid rgba(56, 189, 248, 0.45) !important;
    }

    .hero-saas {
        background: linear-gradient(135deg, rgba(6, 182, 212, 0.22) 0%, rgba(16, 185, 129, 0.16) 50%, rgba(99, 102, 241, 0.22) 100%);
        border: 1px solid rgba(103, 232, 249, 0.35);
        border-radius: 24px;
        padding: 32px 30px;
        margin-bottom: 20px;
        box-shadow: 0 24px 60px rgba(0, 0, 0, 0.55);
    }

    .hero-badge {
        display: inline-flex;
        align-items: center;
        padding: 5px 14px;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        color: #67e8f9;
        background: rgba(8, 145, 178, 0.22);
        border: 1px solid rgba(103, 232, 249, 0.4);
        margin-bottom: 12px;
    }

    .hero-saas h1 {
        font-size: 2.35rem;
        font-weight: 800;
        margin: 0 0 8px 0;
        background: linear-gradient(90deg, #ffffff 0%, #a5f3fc 55%, #6ee7b7 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .hero-saas p {
        font-size: 1rem;
        color: #cbd5e1;
        margin: 0;
        max-width: 760px;
    }

    .metric-row {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
        gap: 14px;
        margin-bottom: 22px;
    }

    .metric-tile {
        background: rgba(15, 23, 42, 0.78);
        border: 1px solid rgba(148, 163, 184, 0.18);
        border-radius: 18px;
        padding: 15px 18px;
    }

    .metric-k {
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #94a3b8;
    }

    .metric-v {
        font-size: 1.25rem;
        font-weight: 800;
        color: #f8fafc;
        margin-top: 4px;
    }

    .glass-panel {
        background: rgba(15, 23, 42, 0.76);
        border: 1px solid rgba(148, 163, 184, 0.2);
        border-radius: 20px;
        padding: 20px;
        margin-bottom: 16px;
    }

    .diagnosis-banner {
        border-radius: 20px;
        padding: 22px 24px;
        margin-bottom: 16px;
    }

    .risk-low {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.18), rgba(6, 182, 212, 0.12));
        border: 1px solid rgba(52, 211, 153, 0.45);
        border-left: 6px solid #10b981;
    }

    .risk-moderate {
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.18), rgba(251, 191, 36, 0.10));
        border: 1px solid rgba(251, 191, 36, 0.45);
        border-left: 6px solid #f59e0b;
    }

    .risk-high {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.22), rgba(244, 63, 94, 0.12));
        border: 1px solid rgba(248, 113, 113, 0.5);
        border-left: 6px solid #ef4444;
    }

    .risk-tag {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.74rem;
        font-weight: 800;
        letter-spacing: 0.06em;
        margin-bottom: 10px;
    }

    .tag-low { background: rgba(16, 185, 129, 0.22); color: #6ee7b7; border: 1px solid rgba(52, 211, 153, 0.45); }
    .tag-moderate { background: rgba(245, 158, 11, 0.22); color: #fcd34d; border: 1px solid rgba(251, 191, 36, 0.45); }
    .tag-high { background: rgba(239, 68, 68, 0.25); color: #fca5a5; border: 1px solid rgba(248, 113, 113, 0.5); }

    .med-item {
        background: rgba(30, 41, 59, 0.75);
        border: 1px solid rgba(56, 189, 248, 0.25);
        border-radius: 14px;
        padding: 12px 16px;
        margin-bottom: 10px;
        color: #f8fafc;
        font-weight: 500;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(15, 23, 42, 0.7);
        padding: 6px;
        border-radius: 14px;
        border: 1px solid rgba(148, 163, 184, 0.18);
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 8px 16px;
        color: #cbd5e1;
        font-weight: 600;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, #06b6d4, #10b981) !important;
        color: #050914 !important;
        font-weight: 800 !important;
    }

    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #06b6d4 0%, #10b981 100%);
        color: #050914;
        font-weight: 800;
        font-size: 1rem;
        border: none;
        border-radius: 14px;
        padding: 0.85rem 1.3rem;
    }

    .stDownloadButton > button {
        width: 100%;
        background: rgba(15, 23, 42, 0.92);
        color: #67e8f9;
        font-weight: 700;
        border: 1px solid rgba(103, 232, 249, 0.5);
        border-radius: 14px;
        padding: 0.8rem 1.2rem;
    }

    .saas-footer {
        margin-top: 40px;
        padding-top: 16px;
        border-top: 1px solid rgba(148, 163, 184, 0.16);
        text-align: center;
        color: #94a3b8;
        font-size: 0.85rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------------------------------------------------------------
# 3. Clinical Knowledge Base (Cancer Status + Specific Medicines)
# ------------------------------------------------------------------
CLINICAL_KB = {
    "Normal Skin / No Cancer Detected": {
        "cancer_status": "No Cancer Detected",
        "risk": "LOW",
        "risk_rgb": (16, 185, 129),
        "summary": "Image mein koi abnormal dark lesion, irregular border, ya malignant skin pattern detect nahi hua.",
        "medicines": [
            "Gentle pH-balanced Cleanser (Subah aur raat use karein)",
            "Ceramide & Glycerin Moisturizer (Skin barrier healthy rakhne ke liye)",
            "Broad-Spectrum Sunscreen SPF 50+ (Dhoop mein jane se 20 min pehle)",
        ],
        "advice": "Rozana sunscreen lagayein, skin ko hydrated rakhein, aur agar future mein koi naya til/daagh tezi se badhe to dermatologist se check karwayein.",
    },
    "Benign Mole / Mild
