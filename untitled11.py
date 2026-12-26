import datetime
import numpy as np
from PIL import Image
from fpdf import FPDF
import streamlit as st

st.set_page_config(
    page_title="Skin Cancer Diagnostic App",
    page_icon="🩺",
    layout="centered",
)

# Dark Mode Custom CSS
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }
    .report-card {
        background-color: #1a1f2c;
        padding: 22px;
        border-radius: 12px;
        border-left: 5px solid #00d4ff;
        margin-top: 16px;
        margin-bottom: 16px;
    }
    .badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-weight: bold;
        font-size: 0.9rem;
        color: #ffffff;
    }
    .stButton>button, .stDownloadButton>button {
        background-color: #00d4ff;
        color: #0e1117;
        font-weight: bold;
        border-radius: 8px;
        width: 100%;
        border: none;
        padding: 0.55rem 1rem;
    }
    .stButton>button:hover, .stDownloadButton>button:hover {
        background-color: #00a3cc;
        color: #ffffff;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🩺 Skin Cancer Diagnostic System")

# Condition Details: Risk Level, Color, Advice & General Medicine / Care Guidance
CLASS_INFO = {
    "Benign Mole / Mild": {
        "risk": "Low Risk",
        "color": "#22c55e",
        "level_pct": 25,
        "advice": "Monitor regularly for changes in size, shape, or color.",
        "medicine": "No prescription medicine usually needed. Use broad-spectrum sunscreen (SPF 50+) daily and gentle moisturizer if dry.",
    },
    "Actinic Keratosis": {
        "risk": "Moderate Risk",
        "color": "#f59e0b",
        "level_pct": 55,
        "advice": "Schedule a dermatologist check-up for clinical evaluation.",
        "medicine": "Common dermatologist-prescribed topical options include Fluorouracil (5-FU) cream, Imiquimod cream, or Diclofenac gel (use only on doctor's advice).",
    },
    "Basal Cell Carcinoma": {
        "risk": "High Risk",
        "color": "#f97316",
        "level_pct": 80,
        "advice": "Consult a dermatologist promptly for biopsy and proper treatment.",
        "medicine": "Topical Imiquimod or 5-FU may be prescribed for superficial cases; most cases require minor surgical removal or targeted therapy by a specialist.",
    },
    "Melanoma": {
        "risk": "Critical Risk",
        "color": "#ef4444",
        "level_pct": 95,
        "advice": "Seek immediate evaluation from a dermatologist or oncologist.",
        "medicine": "Do NOT self-medicate. Requires urgent specialist care (surgical excision, immunotherapy, or targeted therapy as prescribed by an oncologist).",
    },
}


def safe_text(text: str) -> str:
    """Ensure text is Latin-1 safe so PDF generation never crashes."""
    return str(text).encode("latin-1", "replace").decode("latin-1")


def create_pdf_report(
    report_date: str,
    name: str,
    age: int,
    prediction: str,
    confidence: float,
    risk: str,
    advice: str,
    medicine: str,
) -> bytes:
    """Generate a clean, safe PDF diagnostic report and return bytes."""
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Header
    pdf.set_font("Helvetica", "B", 18)
    pdf.set_text_color(0, 102, 153)
    pdf.cell(0, 12, safe_text("Skin Cancer Diagnostic Report"), ln=True, align="C")

    pdf.set_draw_color(0, 150, 200)
    pdf.set_line_width(0.6)
    pdf.line(15, 25, 195, 25)
    pdf.ln(8)

    # Patient Info
    pdf.set_text_color(30, 30, 30)
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, safe_text("Patient Information"), ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 7, safe_text(f"Date: {report_date}"), ln=True)
    pdf.cell(0, 7, safe_text(f"Patient Name: {name}"), ln=True)
    pdf.cell(0, 7, safe_text(f"Age: {age}"), ln=True)
    pdf.ln(5)

    # Diagnostic Summary
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, safe_text("Diagnostic Summary"), ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 7, safe_text(f"Prediction: {prediction}"), ln=True)
    pdf.cell(0, 7, safe_text(f"Confidence Score: {confidence}%"), ln=True)
    pdf.cell(0, 7, safe_text(f"Risk Level: {risk}"), ln=True)
    pdf.ln(3)

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, safe_text("Recommendation:"), ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(0, 6, safe_text(advice))
    pdf.ln(3)

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, safe_text("General Medicine / Care Information:"), ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(0, 6, safe_text(medicine))
    pdf.ln(8)

    # Disclaimer
