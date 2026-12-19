import time
from datetime import datetime
import streamlit as st
from PIL import Image
from fpdf import FPDF

# 1. Page Configuration
st.set_page_config(
    page_title="DermaAI Studio — Next-Gen Skin Triage",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 2. Next-Gen Glassmorphism + Neon Clinical CSS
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

    /* Hide Streamlit top chrome tint while keeping controls usable */
    header[data-testid="stHeader"] {
        background: rgba(5, 9, 20, 0.65);
        backdrop-filter: blur(12px);
    }

    /* Sidebar Glass Panel */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #091124 0%, #060b18 100%);
        border-right: 1px solid rgba(56, 189, 248, 0.22);
    }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] h4,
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

    /* Hero Banner */
    .hero-saas {
        position: relative;
        overflow: hidden;
        background: linear-gradient(135deg, rgba(6, 182, 212, 0.22) 0%, rgba(16, 185, 129, 0.16) 50%, rgba(99, 102, 241, 0.22) 100%);
        border: 1px solid rgba(103, 232, 249, 0.35);
        border-radius: 24px;
        padding: 34px 32px;
        margin-bottom: 20px;
        box-shadow: 0 24px 60px rgba(0, 0, 0, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.12);
    }
    .hero-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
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
        font-size: 2.45rem;
        font-weight: 800;
        letter-spacing: -0.03em;
        margin: 0 0 8px 0;
        background: linear-gradient(90deg, #ffffff 0%, #a5f3fc 55%, #6ee7b7 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero-saas p {
        font-size: 1.04rem;
        color: #cbd5e1;
        margin: 0;
        max-width: 720px;
    }

    /* Metric Strip */
    .metric-row {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
        gap: 14px;
        margin-bottom: 22px;
    }
    .metric-tile {
        background: rgba(15, 23, 42, 0.78);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(148, 163, 184, 0.18);
        border-radius: 18px;
        padding: 16px 18px;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .metric-tile:hover {
        transform: translateY(-2px);
        border-color: rgba(56, 189, 248, 0.45);
    }
    .metric-k {
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #94a3b8;
    }
    .metric-v {
        font-size: 1.35rem;
        font-weight: 800;
        color: #f8fafc;
        margin-top: 4px;
    }

    /* Glass Cards */
    .glass-panel {
        background: rgba(15, 23, 42, 0.76);
        backdrop-filter: blur(14px);
        border: 1px solid rgba(148, 163, 184, 0.2);
        border-radius: 20px;
        padding: 22px;
        margin-bottom: 16px;
    }
    .diagnosis-banner {
        background: linear-gradient(135deg, rgba(14, 165, 233, 0.18), rgba(16, 185, 129, 0.12));
        border: 1px solid rgba(52, 211, 153, 0.35);
        border-left: 6px solid #34d399;
        border-radius: 20px;
        padding: 22px 24px;
        margin-bottom: 16px;
    }
    .risk-tag {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.74rem;
        font-weight: 800;
        letter-spacing: 0.06em;
        background: rgba(52, 211, 153, 0.18);
        color: #6ee7b7;
        border: 1px solid rgba(52, 211, 153, 0.45);
        margin-bottom: 10px;
    }
    .med-item {
        background: rgba(30, 41, 59, 0.72);
        border: 1px solid rgba(56, 189, 248, 0.25);
        border-radius: 14px;
        padding: 12px 16px;
        margin-bottom: 10px;
        color: #f8fafc;
        font-weight: 500;
    }

    /* Tabs Polish */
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

    /* Primary Button */
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #06b6d4 0%, #10b981 100%);
        color: #050914;
        font-weight: 800;
        font-size: 1rem;
        border: none;
        border-radius: 14px;
        padding: 0.85rem 1.3rem;
        box-shadow: 0 10px 26px rgba(6, 182, 212, 0.28);
        transition: transform 0.18s ease, box-shadow 0.18s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 14px 32px rgba(16, 185, 129, 0.35);
    }

    /* Download Button */
    .stDownloadButton > button {
        width: 100%;
        background: rgba(15, 23, 42, 0.9);
        color: #67e8f9;
        font-weight: 700;
        border: 1px solid rgba(103, 232, 249, 0.5);
        border-radius: 14px;
        padding: 0.8rem 1.2rem;
    }
    .stDownloadButton > button:hover {
        background: rgba(6, 182, 212, 0.16);
        color: #ffffff;
    }

    /* Footer */
    .saas-footer {
        margin-top: 42px;
        padding-top: 18px;
        border-top: 1px solid rgba(148, 163, 184, 0.16);
        text-align: center;
        color: #94a3b8;
        font-size: 0.85rem;
    }
</style>
""",
    unsafe_allow_html=True,
)

# 3. Clinical Knowledge Base (Replace with your trained model classes)
CLINICAL_KB = {
    "Normal Skin (Sample Result)": {
        "risk": "LOW",
        "summary": "No acute lesion pattern detected. Skin barrier appears balanced and hydrated.",
        "scores": {"Normal Skin": 92.5, "Eczema": 4.8, "Contact Dermatitis": 2.7},
        "medicines": [
            "Gentle pH-balanced cleanser (twice daily)",
            "Ceramide & glycerin barrier moisturizer",
            "Broad-spectrum sunscreen SPF 50+ (morning)",
        ],
        "advice": "Avoid harsh scrubs, stay hydrated, and reapply sunscreen outdoors.",
    },
    "Eczema / Dermatitis": {
        "risk": "MODERATE",
        "summary": "Features consistent with dryness, inflammation, or barrier irritation.",
        "scores": {"Eczema": 86.4, "Contact Dermatitis": 9.1, "Normal Skin": 4.5},
        "medicines": [
            "Hydrocortisone 1% topical cream (short-term relief if advised)",
            "Fragrance-free ointment / barrier cream",
            "Oral antihistamine only if directed by a physician",
        ],
        "advice": "Use lukewarm water, pat dry gently, and avoid perfumed soaps.",
    },
}


def _latin1_safe(text: str) -> str:
    return str(text).encode("latin-1", errors="replace").decode("latin-1")


# 4. PDF Report Generator (fpdf & fpdf2 compatible)
def create_pdf_report(
    patient_name: str,
    age: int,
    gender: str,
