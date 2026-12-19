import streamlit as st
from PIL import Image
from fpdf import FPDF
from datetime import datetime
import time

# 1. Page Configuration
st.set_page_config(
    page_title="DermaAI Pro - Skin Diagnostic Suite",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Stylish Dark Mode CSS (Sidebar text 100% clear & visible)
st.markdown("""
<style>
    .stApp {
        background-color: #0b1120;
        color: #f1f5f9;
    }

    /* Sidebar Background & Clear Text */
    section[data-testid="stSidebar"] {
        background-color: #0f172a;
        border-right: 1px solid #1e293b;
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
        color: #0f172a !important;
        background-color: #f8fafc !important;
        font-weight: 500;
    }

    /* Hero Banner */
    .hero-box {
        background: linear-gradient(135deg, #0ea5e9 0%, #6366f1 100%);
        padding: 36px 28px;
        border-radius: 18px;
        color: #ffffff;
        text-align: center;
        margin-bottom: 28px;
        box-shadow: 0 12px 30px rgba(14, 165, 233, 0.25);
    }
    .hero-box h1 {
        font-size: 2.3rem;
        font-weight: 800;
        margin-bottom: 8px;
        color: #ffffff;
    }
    .hero-box p {
        font-size: 1.05rem;
        color: #e0f2fe;
        margin: 0;
    }

    /* Cards */
    .glass-card {
        background: #1e293b;
        padding: 22px;
        border-radius: 14px;
        border: 1px solid #334155;
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.25);
        margin-bottom: 18px;
    }
    .result-card {
        background: linear-gradient(145deg, #1e293b, #0f172a);
        padding: 24px;
        border-radius: 16px;
        border-left: 6px solid #38bdf8;
        border-top: 1px solid #334155;
        border-right: 1px solid #334155;
        border-bottom: 1px solid #334155;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.35);
        margin-top: 14px;
        margin-bottom: 18px;
    }
    .med-card {
        background: #172554;
        padding: 20px;
        border-radius: 14px;
        border: 1px solid #1d4ed8;
        margin-top: 16px;
        margin-bottom: 18px;
    }
    .badge {
        display: inline-block;
        padding: 5px 14px;
        border-radius: 20px;
        background-color: rgba(56, 189, 248, 0.15);
        color: #38bdf8;
        border: 1px solid #38bdf8;
        font-weight: 600;
        font-size: 0.8rem;
        margin-bottom: 10px;
    }
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
        gap: 16px;
        margin-top: 28px;
    }
    .feature-item {
        background: #1e293b;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 18px;
        text-align: center;
    }

    /* Buttons */
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #0284c7, #6366f1);
        color: white;
        font-weight: 700;
        font-size: 1rem;
        padding: 0.75rem 1.2rem;
        border: none;
        border-radius: 12px;
        transition: 0.25s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 18px rgba(99, 102, 241, 0.45);
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #94a3b8;
        font-size: 0.85rem;
        margin-top: 45px;
        padding-top: 18px;
        border-top: 1px solid #1e293b;
    }
</style>
""", unsafe_allow_html=True)

# 3. Sample Medicine & Care Database
MEDICINE_DB = {
    "Normal Skin (Sample Result)": {
        "recommendation": "Koi major skin issue detect nahi hua. Daily skincare routine jaari rakhein.",
        "medicines": [
            "Daily Gentle Cleanser (Cetaphil / CeraVe)",
            "Moisturizing Lotion (Fragrance-free)",
            "Broad-Spectrum Sunscreen SPF 50+"
        ],
        "advice": "Dhoop mein nikalne se 20 minute pehle sunscreen lagayein aur paani zyada piyen."
    },
    "Eczema / Dermatitis": {
        "recommendation": "Skin mein dryness aur irritation ke asar hain.",
        "medicines": [
            "Hydrocortisone 1% Cream (halki kharish/sujan ke liye)",
            "Ceramide-rich Barrier Repair Cream",
            "Non-drowsy Antihistamine (agar kharish zyada ho - doctor ke mashware se)"
        ],
        "advice": "Garam paani se nahane aur scented soaps se parhez karein."
    }
}

# 4. Fixed PDF Report Generator Function
def create_pdf_report(patient_name, age, gender, result, confidence, info):
    pdf = FPDF()
    pdf.add_page()

    pdf.set_fill_color(15, 23, 42)
    pdf.rect(0, 0, 210, 35, 'F')
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Arial", 'B', 20)
    pdf.cell(0, 12, "DermaAI Pro - Skin Analysis Report", ln=True, align='C')
    pdf.set_font("Arial", '', 10)
    pdf.cell(0, 8, f"Generated on: {datetime.now().strftime('%d %B %Y, %I:%M %p')}", ln=True, align='C')

    pdf.ln(18)
    pdf.set_text_color(0, 0, 0)

    pdf.set_font("Arial", 'B', 13)
    pdf.cell(0, 8, "1. Patient Information", ln=True)
    pdf.set_font("Arial", '', 11)
    pdf.cell(0, 7, f"Name: {patient_name}", ln=True)
    pdf.cell(0, 7, f"Age: {age} years  |  Gender: {gender}", ln=True)
    pdf.ln(6)

    pdf.set_font("Arial", 'B', 13)
    pdf.cell(0, 8, "2. AI Analysis Summary", ln=True)
    pdf.set_font("Arial", '', 11)
    pdf.cell(0, 7, f"Predicted Condition: {result}", ln=True)
    pdf.cell(0, 7, f"Model Confidence: {confidence:.2f}%", ln=True)
    pdf.multi_cell(0, 7, f"Recommendation: {info['recommendation']}")
    pdf.ln(6)

    pdf.set_font("Arial", 'B', 13)
    pdf.cell(0, 8, "3. Suggested Medicines & Skincare", ln=True)
    pdf.set_font("Arial", '', 11)
    for med in info["medicines"]:
        pdf.cell(0, 7, f"- {med}", ln=True)
    pdf.ln(3)
    pdf.multi_cell(0, 7, f"Care Advice: {info['advice']}")

    pdf.ln(10)
    pdf.set_font("Arial", 'I', 9)
    pdf.set_text_color(100, 100, 100)
    pdf.multi_cell(
        0, 5,
        "Disclaimer: This report is generated by an AI educational tool and is NOT a substitute "
        "for a professional medical diagnosis. Please consult a qualified dermatologist before starting any medication."
    )

    # Fix for both fpdf (str) and fpdf2 (bytearray)
    pdf_output = pdf.output(dest='S')
    if isinstance(pdf_output, str):
        return pdf_output.encode('latin-1')
    return bytes(pdf_output)

# 5. Sidebar: Patient Info & Guide
with st.sidebar:
    st.markdown("## 🩺 DermaAI Pro")
    st.caption("AI-Powered Skin Diagnostic Suite")
    st.divider()

    st.markdown("### 👤 Patient Details")
    patient_name = st.text_input("Patient Name", value="Guest Patient")
    age = st.number_input("Age", min_value=1, max_value=120, value=22)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])

    st.divider()
    st.markdown("### 📌 How to Use")
    st.markdown("""
    1. Side bar mein patient ki details likhein.
    2. Saaf roshni mein skin ki image upload karein.
    3. **Analyze Image** click kar ke result aur **PDF Report** hasil karein.
    """)
    st.divider()
    st.warning("**Medical Disclaimer:** Ye tool educational purpose ke liye hai. Dawai lene se pehle dermatologist se zaroor mashwara karein.")

# 6. Hero Section
st.markdown("""
<div class="hero-box">
    <h1>🩺 DermaAI Pro — Skin Disease Classifier</h1>
    <p>Upload skin image for instant AI screening, medicine guidance & downloadable PDF report.</p>
</div>
""", unsafe_allow_html=True)

# 7. Main 2-Column Layout
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("### 📤 1. Upload Skin Image")
    uploaded_file = st.file_uploader(
        "Supported formats: JPG, JPEG, PNG",
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed"
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption=f"Patient: {patient_name}", use_container_width=True)
    else:
        st.markdown("""
        <div class="glass-card" style="text-align: center; color: #94a3b
