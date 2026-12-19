import time
from datetime import datetime
import streamlit as st
from PIL import Image
from fpdf import FPDF

# 1. Page Configuration
st.set_page_config(
    page_title="DermaAI Studio — Clinical Skin Triage",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 2. High-Standard Dark Clinical CSS
st.markdown(
    """
<style>
    :root {
        --bg-primary: #070d19;
        --bg-secondary: #0f172a;
        --bg-card: #111c33;
        --border-subtle: rgba(148, 163, 184, 0.18);
        --text-main: #f8fafc;
        --text-muted: #94a3b8;
        --accent: #38bdf8;
        --accent-2: #818cf8;
    }

    .stApp {
        background: radial-gradient(circle at top right, #10203d 0%, #070d19 55%);
        color: var(--text-main);
    }

    /* Sidebar Styling & High Contrast */
    section[data-testid="stSidebar"] {
        background-color: #0b1324;
        border-right: 1px solid var(--border-subtle);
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
        color: #f1f5f9 !important;
    }
    section[data-testid="stSidebar"] input,
    section[data-testid="stSidebar"] select {
        background-color: #f8fafc !important;
        color: #0f172a !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
    }

    /* Hero Banner */
    .hero-panel {
        background: linear-gradient(125deg, rgba(14, 165, 233, 0.22), rgba(99, 102, 241, 0.22));
        border: 1px solid rgba(56, 189, 248, 0.35);
        border-radius: 20px;
        padding: 32px 28px;
        margin-bottom: 24px;
        box-shadow: 0 20px 45px rgba(2, 6, 23, 0.55);
    }
    .hero-kicker {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        color: #7dd3fc;
        background: rgba(14, 165, 233, 0.16);
        border: 1px solid rgba(125, 211, 252, 0.35);
        margin-bottom: 10px;
    }
    .hero-title {
        font-size: 2.2rem;
        font-weight: 800;
        margin: 0 0 8px 0;
        color: #ffffff;
    }
    .hero-sub {
        font-size: 1.02rem;
        color: #cbd5e1;
        margin: 0;
    }

    /* KPI Strip */
    .kpi-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
        gap: 14px;
        margin-bottom: 24px;
    }
    .kpi-card {
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: 14px;
        padding: 16px 18px;
    }
    .kpi-label {
        font-size: 0.78rem;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .kpi-value {
        font-size: 1.35rem;
        font-weight: 700;
        color: #f8fafc;
        margin-top: 4px;
    }

    /* Surface Cards */
    .surface-card {
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: 16px;
        padding: 22px;
        margin-bottom: 18px;
    }
    .diagnosis-card {
        background: linear-gradient(160deg, #13223f 0%, #0d1629 100%);
        border: 1px solid rgba(56, 189, 248, 0.35);
        border-left: 6px solid #38bdf8;
        border-radius: 16px;
        padding: 22px;
        margin-bottom: 16px;
    }
    .rx-card {
        background: rgba(30, 58, 138, 0.32);
        border: 1px solid rgba(96, 165, 250, 0.4);
        border-radius: 16px;
        padding: 20px;
        margin: 16px 0;
    }
    .status-pill {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        background: rgba(34, 197, 94, 0.16);
        color: #86efac;
        border: 1px solid rgba(74, 222, 128, 0.35);
        margin-bottom: 10px;
    }

    /* Primary Action Button */
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #0284c7 0%, #4f46e5 100%);
        color: #ffffff;
        font-weight: 700;
        border: none;
        border-radius: 12px;
        padding: 0.78rem 1.2rem;
    }
    .stButton > button:hover {
        filter: brightness(1.08);
    }

    /* Footer */
    .app-footer {
        margin-top: 40px;
        padding-top: 18px;
        border-top: 1px solid var(--border-subtle);
        text-align: center;
        color: var(--text-muted);
        font-size: 0.85rem;
    }
</style>
""",
    unsafe_allow_html=True,
)

# 3. Knowledge Base (Replace / expand with your trained model classes)
CLINICAL_KB = {
    "Normal Skin (Sample Result)": {
        "risk": "Low",
        "summary": "No acute lesion pattern detected. Skin barrier appears balanced.",
        "medicines": [
            "Gentle pH-balanced cleanser (twice daily)",
            "Ceramide & glycerin moisturizer",
            "Broad-spectrum sunscreen SPF 50+ (morning)",
        ],
        "advice": "Avoid harsh scrubs, stay hydrated, and reapply sunscreen outdoors.",
    },
    "Eczema / Dermatitis": {
        "risk": "Moderate",
        "summary": "Features consistent with dryness, inflammation, or barrier irritation.",
        "medicines": [
            "Hydrocortisone 1% topical cream (short-term relief if advised)",
            "Fragrance-free ointment/barrier cream",
            "Oral antihistamine only if directed by a physician",
        ],
        "advice": "Use lukewarm water, pat dry gently, and avoid perfumed soaps.",
    },
}


def _latin1_safe(text: str) -> str:
    return str(text).encode("latin-1", errors="replace").decode("latin-1")


# 4. PDF Generator (compatible with both fpdf and fpdf2)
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

    pdf.set_fill_color(11, 19, 36)
    pdf.rect(0, 0, 210, 34, "F")
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Arial", "B", 18)
    pdf.cell(0, 12, "DermaAI Studio - Clinical Triage Report", ln=True, align="C")
    pdf.set_font("Arial", "", 10)
    pdf.cell(
        0,
        8,
        f"Generated: {datetime.now().strftime('%d %b %Y, %I:%M %p')}",
        ln=True,
        align="C",
    )

    pdf.ln(16)
    pdf.set_text_color(15, 23, 42)

    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "Patient Details", ln=True)
    pdf.set_font("Arial", "", 11)
    pdf.cell(0, 7, f"Name: {_latin1_safe(patient_name)}", ln=True)
    pdf.cell(0, 7, f"Age: {age}  |  Gender: {_latin1_safe(gender)}", ln=True)
    pdf.ln(5)

    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "AI Screening Summary", ln=True)
    pdf.set_font("Arial", "", 11)
    pdf.cell(0, 7, f"Predicted Condition: {_latin1_safe(condition)}", ln=True)
    pdf.cell(0, 7, f"Risk Level: {_latin1_safe(details['risk'])}", ln=True)
    pdf.cell(0, 7, f"Confidence: {confidence:.2f}%", ln=True)
    pdf.multi_cell(0, 7, f"Summary: {_latin1_safe(details['summary'])}")
    pdf.ln(5)

    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "Suggested Medicines & Skincare", ln=True)
    pdf.set_font("Arial", "", 11)
    for item in details["medicines"]:
        pdf.cell(0, 7, f"- {_latin1_safe(item)}", ln=True)
    pdf.multi_cell(0, 7, f"Care Advice: {_latin1_safe(details['advice'])}")

    pdf.ln(10)
    pdf.set_font("Arial", "I", 9)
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


# 5. Sidebar — Patient Details & Workflow
with st.sidebar:
    st.markdown("## 🩺 DermaAI Studio")
    st.caption("AI Skin Triage & Reporting")
    st.divider()

    st.markdown("### Patient Details")
    patient_name = st.text_input("Patient Name", value="Guest Patient")
    age = st.number_input("Age", min_value=1, max_value=120, value=22)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])

    st.divider()
    st.markdown("### Workflow")
    st.markdown(
        "1. Patient details enter karein.\n"
        "2. Clear skin photo upload karein.\n"
        "3. Run analysis aur PDF report save karein."
    )
    st.divider()
    st.caption("Educational prototype — dermatologist consultation required.")

# 6. Hero & KPI Strip
st.markdown(
    """
<div class="hero-panel">
    <span class="hero-kicker">DERMATOLOGY AI WORKSPACE</span>
    <h1 class="hero-title">DermaAI Studio</h1>
    <p class="hero-sub">Instant skin lesion screening, structured medication notes, and downloadable PDF clinical summary.</p>
</div>
<div class="kpi-grid">
    <div class="kpi-card">
        <div class="kpi-label">Turnaround</div>
        <div class="kpi-value">&lt; 2 sec</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-label">Privacy Mode</div>
        <div class="kpi-value">Session Only</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-label">Export Format</div>
        <div class="kpi-value">PDF Report</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-label">Triage Scope</div>
        <div class="kpi-value">Advisory</div>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# 7. Main Workspace
left_col, right_col = st.columns([1, 1.05], gap="large")

with left_col:
    st.markdown("### 1. Image Capture / Upload")
    uploaded_file = st.file_uploader(
        "Upload JPG, JPEG, or PNG",
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed",
    )

    if uploaded_file is not None:
        img = Image.open(uploaded_file)
        st.image(img, caption=f"{patient_name} ({age}y, {gender})", use_container_width=True)
    else:
        st.markdown(
            """
        <div class="surface-card" style="text-align:center; padding: 44px 20px;">
            <div style="font-size:1.1rem; font-weight:700; color:#f8fafc;">Awaiting Skin Image</div>
            <div style="color:#94a3b8; margin-top:6px;">Use well-lit, focused photography for best results.</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

with right_col:
    st.markdown("### 2. Diagnostic Output & Export")

    if uploaded_file is not None:
        if st.button("Run AI Screening"):
            with st.spinner("Analyzing skin features..."):
                time.sleep(0.8)
                # Replace this block with your loaded ML/DL model inference
                condition = "Normal Skin (Sample Result)"
                confidence = 92.5
                details = CLINICAL_KB[condition]
                st.session_state["screening"] = {
                    "condition": condition,
                    "confidence": confidence,
                    "details": details,
                }

        if "screening" in st.session_state:
            rec = st.session_state["screening"]
            details = rec["details"]

            st.markdown(
                f"""
            <div class="diagnosis-card">
                <span class="status-pill">RISK: {details['risk'].upper()}</span>
                <h3 style="margin:0; color:#ffffff;">{rec['condition']}</h3>
                <p style="margin:8px 0 0 0; color:#cbd5e1;">{details['summary']}</p>
            </div>
            """,
                unsafe_allow_html=True,
            )

            st.progress(min(max(int(round(rec["confidence"])), 0), 100))
            st.caption(f"Model Confidence: {rec['confidence']:.2f}%")

            med_items = "".join(f"<li>{m}</li>" for m in details["medicines"])
            st.markdown(
                f"""
            <div class="rx-card">
                <div style="font-weight:700; color:#93c5fd; margin-bottom:8px;">Suggested Medicines & Skincare</div>
                <ul style="margin:0 0 10px 18px; color:#f1f5f9;">{med_items}</ul>
                <div style="font-size:0.9rem; color:#bfdbfe;"><strong>Care Guidance:</strong> {details['advice']}</div>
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
                label="Download PDF Report",
                data=pdf_bytes,
                file_name=f"DermaAI_Report_{clean_name}.pdf",
                mime="application/pdf",
                use_container_width=True,
            )
    else:
        st.info("Upload an image on the left to run screening, view medicines, and export a PDF report.")

# 8. Footer
st.markdown(
    """
<div class="app-footer">
    DermaAI Studio • Educational Clinical Triage Interface
</div>
""",
    unsafe_allow_html=True,
)
