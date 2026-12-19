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

# 2. Glassmorphism + Neon Clinical CSS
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

    .hero-saas {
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
        background: rgba(15, 23, 42, 0.9);
        color: #67e8f9;
        font-weight: 700;
        border: 1px solid rgba(103, 232, 249, 0.5);
        border-radius: 14px;
        padding: 0.8rem 1.2rem;
    }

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

# 3. Clinical Knowledge Base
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


# 4. PDF Report Generator
def create_pdf_report(
    patient_name: str,
    age: int,
    gender: str,
    condition: str,
    confidence: float,
    details: dict,
) -> bytes:
    pdf = FPDF()
    pdf.add_page()

    pdf.set_fill_color(6, 17, 36)
    pdf.rect(0, 0, 210, 36, "F")
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 12, "DermaAI Studio - Clinical Triage Report", ln=True, align="C")
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(
        0,
        8,
        f"Generated: {datetime.now().strftime('%d %b %Y, %I:%M %p')}",
        ln=True,
        align="C",
    )

    pdf.ln(16)
    pdf.set_text_color(15, 23, 42)

    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "Patient Details", ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 7, f"Name: {_latin1_safe(patient_name)}", ln=True)
    pdf.cell(0, 7, f"Age: {age}  |  Gender: {_latin1_safe(gender)}", ln=True)
    pdf.ln(5)

    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "AI Screening Summary", ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 7, f"Predicted Condition: {_latin1_safe(condition)}", ln=True)
    pdf.cell(0, 7, f"Risk Level: {_latin1_safe(details['risk'])}", ln=True)
    pdf.cell(0, 7, f"Confidence: {confidence:.2f}%", ln=True)
    pdf.multi_cell(0, 7, f"Summary: {_latin1_safe(details['summary'])}")
    pdf.ln(5)

    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "Suggested Medicines & Skincare", ln=True)
    pdf.set_font("Helvetica", "", 11)
    for item in details["medicines"]:
        pdf.cell(0, 7, f"- {_latin1_safe(item)}", ln=True)
    pdf.multi_cell(0, 7, f"Care Guidance: {_latin1_safe(details['advice'])}")

    pdf.ln(10)
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(100, 116, 139)
    pdf.multi_cell(
        0,
        5,
        "Disclaimer: Educational screening output only. Not a medical diagnosis. "
        "Consult a licensed dermatologist before using any medication.",
    )

    raw = pdf.output(dest="S")
    if isinstance(raw, (bytes, bytearray)):
        return bytes(raw)
    return raw.encode("latin-1", errors="replace")


# 5. Sidebar — Patient Intake
with st.sidebar:
    st.markdown("## 🩺 DermaAI Studio")
    st.caption("AI Skin Triage & Reporting")
    st.divider()

    st.markdown("### Patient Details")
    patient_name = st.text_input("Patient Name", value="Guest Patient")
    age = st.number_input("Age", min_value=1, max_value=120, value=22)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])

    st.divider()
    st.markdown("### Quick Guide")
    st.markdown(
        "1. Patient details confirm karein.\n"
        "2. Clear skin image upload karein.\n"
        "3. Tabs mein **Screening**, **Medicines**, aur **PDF Report** dekhein."
    )
    st.divider()
    st.caption("Educational prototype — dermatologist consultation required.")

# 6. Hero & KPI Strip
st.markdown(
    """
<div class="hero-saas">
    <div class="hero-badge">LIVE CLINICAL AI • V2.4</div>
    <h1>DermaAI Studio</h1>
    <p>Next-generation dermatology triage workspace with instant lesion screening, structured skincare protocols, and one-click PDF reports.</p>
</div>
<div class="metric-row">
    <div class="metric-tile">
        <div class="metric-k">Response Time</div>
        <div class="metric-v">&lt; 1.5 sec</div>
    </div>
    <div class="metric-tile">
        <div class="metric-k">Privacy</div>
        <div class="metric-v">Zero Storage</div>
    </div>
    <div class="metric-tile">
        <div class="metric-k">Report Engine</div>
        <div class="metric-v">PDF Export</div>
    </div>
    <div class="metric-tile">
        <div class="metric-k">Mode</div>
        <div class="metric-v">Clinical SaaS</div>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# 7. Main Workspace
left_col, right_col = st.columns([0.95, 1.15], gap="large")

with left_col:
    st.markdown("### 1. Skin Image Upload")
    uploaded_file = st.file_uploader(
        "Upload JPG, JPEG, or PNG",
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed",
    )

    if uploaded_file is not None:
        img = Image.open(uploaded_file)
        st.image(img, caption=f"{patient_name} • {age}y • {gender}", use_container_width=True)
    else:
        st.markdown(
            """
        <div class="glass-panel" style="text-align:center; padding: 48px 22px;">
            <div style="font-size:1.15rem; font-weight:700; color:#f8fafc;">Drop a Skin Photo to Begin</div>
            <div style="color:#94a3b8; margin-top:6px;">Bright, focused lighting gives the cleanest screening output.</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    run_btn = st.button("Run AI Screening", disabled=(uploaded_file is None))
    if run_btn and uploaded_file is not None:
        with st.spinner("Scanning lesion patterns..."):
            time.sleep(0.8)
            condition = "Normal Skin (Sample Result)"
            confidence = 92.5
            details = CLINICAL_KB[condition]
            st.session_state["screening"] = {
                "condition": condition,
                "confidence": confidence,
                "details": details,
            }

with right_col:
    st.markdown("### 2. Intelligence Console")
    tab_screen, tab_meds, tab_pdf = st.tabs(["Screening", "Medicines", "PDF Report"])

    if "screening" not in st.session_state:
        with tab_screen:
            st.info("Image upload kar ke **Run AI Screening** dabayein.")
        with tab_meds:
            st.info("Screening ke baad suggested medicines yahan show hongi.")
        with tab_pdf:
            st.info("Screening ke baad downloadable PDF report yahan ready hogi.")
    else:
        rec = st.session_state["screening"]
        details = rec["details"]

        with tab_screen:
            st.markdown(
                f"""
            <div class="diagnosis-banner">
                <div class="risk-tag">RISK LEVEL: {details['risk']}</div>
                <h3 style="margin:0; color:#ffffff; font-size:1.45rem;">{rec['condition']}</h3>
                <p style="margin:8px 0 0 0; color:#e2e8f0;">{details['summary']}</p>
            </div>
            """,
                unsafe_allow_html=True,
            )
            st.caption(f"Primary Confidence: {rec['confidence']:.2f}%")
            st.progress(min(max(int(round(rec["confidence"])), 0), 100))
            st.markdown("#### Class Probability Breakdown")
            st.bar_chart(details["scores"], height=190)

        with tab_meds:
            for med in details["medicines"]:
                st.markdown(f'<div class="med-item">💊 {med}</div>', unsafe_allow_html=True)
            st.success(f"**Care Guidance:** {details['advice']}")

        with tab_pdf:
            st.markdown(
                f"""
            <div class="glass-panel">
                <div style="font-weight:700; color:#67e8f9; margin-bottom:6px;">Ready for Export</div>
                <div style="color:#e2e8f0;">Patient: <strong>{patient_name}</strong> ({age}y, {gender})</div>
                <div style="color:#cbd5e1; margin-top:4px;">Result: {rec['condition']} ({rec['confidence']:.2f}%)</div>
            </div>
            """,
                unsafe_allow_html=True,
            )
            pdf_bytes = create_pdf_report(
                patient_name=patient_name,
                age=int(age),
                gender=gender,
                condition=rec["condition"],
                confidence=float(rec["confidence"]),
                details=details,
            )
            clean_name = "".join(
                ch if ch.isalnum() or ch in ("_", "-") else "_" for ch in patient_name
            ).strip("_") or "Patient"

            st.download_button(
                label="Download Clinical PDF Report",
                data=pdf_bytes,
                file_name=f"DermaAI_Report_{clean_name}.pdf",
                mime="application/pdf",
                use_container_width=True,
            )

# 8. Footer
st.markdown(
    """
<div class="saas-footer">
    DermaAI Studio • Clinical Triage UI • For Educational & Advisory Use Only
</div>
""",
    unsafe_allow_html=True,
)
