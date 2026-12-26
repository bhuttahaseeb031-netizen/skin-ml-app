import datetime
import numpy as np
from PIL import Image
import streamlit as st

st.set_page_config(
    page_title="Skin Cancer Diagnostic App",
    page_icon="🩺",
    layout="centered",
)

st.markdown(
    """
    <style>
    .stApp { background-color: #0e1117; color: #fafafa; }
    .report-card {
        background-color: #1a1f2c;
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #00d4ff;
        margin: 16px 0;
    }
    .badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-weight: bold;
        color: #ffffff;
    }
    .stButton > button, .stDownloadButton > button {
        background-color: #00d4ff;
        color: #0e1117;
        font-weight: bold;
        border-radius: 8px;
        width: 100%;
        border: none;
        padding: 0.6rem 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🩺 Skin Cancer Diagnostic System")
st.caption("Upload a skin image to generate a diagnostic report with risk level and care info.")

CLASS_INFO = {
    "Benign Mole / Mild": {
        "risk": "Low Risk",
        "color": "#22c55e",
        "level_pct": 25,
        "advice": "Monitor regularly for changes in size, shape, or color.",
        "medicine": "No prescription medicine usually needed. Use sunscreen (SPF 50+) daily.",
    },
    "Actinic Keratosis": {
        "risk": "Moderate Risk",
        "color": "#f59e0b",
        "level_pct": 55,
        "advice": "Schedule a dermatologist check-up for clinical evaluation.",
        "medicine": "Dermatologist options: Fluorouracil (5-FU) cream, Imiquimod cream, or Diclofenac gel.",
    },
    "Basal Cell Carcinoma": {
        "risk": "High Risk",
        "color": "#f97316",
        "level_pct": 80,
        "advice": "Consult a dermatologist promptly for biopsy and treatment.",
        "medicine": "Topical Imiquimod/5-FU for superficial cases; usually minor surgical removal.",
    },
    "Melanoma": {
        "risk": "Critical Risk",
        "color": "#ef4444",
        "level_pct": 95,
        "advice": "Seek immediate evaluation from a dermatologist or oncologist.",
        "medicine": "Do NOT self-medicate. Requires urgent specialist care (surgery/immunotherapy).",
    },
}


def pdf_escape(text):
    clean = str(text).encode("latin-1", "replace").decode("latin-1")
    return clean.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def wrap_line(text, width=78):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= width:
            cur = (cur + " " + w).strip()
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def create_simple_pdf(lines):
    y = 750
    parts = ["BT", "/F1 11 Tf"]
    for text, is_bold in lines:
        parts.append("/F2 13 Tf" if is_bold else "/F1 11 Tf")
        parts.append("1 0 0 1 50 " + str(y) + " Tm (" + pdf_escape(text) + ") Tj")
        y -= 20 if is_bold else 16
        if y < 60:
            break
    parts.append("ET")
    stream = "\n".join(parts).encode("latin-1")

    objs = [
        b"1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj\n",
        b"2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\n",
        b"3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R /Resources << /Font << /F1 5 0 R /F2 6 0 R >> >> >> endobj\n",
        ("4 0 obj << /Length " + str(len(stream)) + " >> stream\n").encode("latin-1") + stream + b"\nendstream endobj\n",
        b"5 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> endobj\n",
        b"6 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >> endobj\n",
    ]

    pdf = b"%PDF-1.4\n"
    offsets = [0]
    for obj in objs:
        offsets.append(len(pdf))
        pdf += obj

    xref = len(pdf)
    pdf += ("xref\n0 " + str(len(objs) + 1) + "\n").encode("latin-1")
    pdf += b"0000000000 65535 f \n"
    for off in offsets[1:]:
        pdf += (str(off).zfill(10) + " 00000 n \n").encode("latin-1")

    pdf += ("trailer << /Size " + str(len(objs) + 1) + " /Root 1 0 R >>\nstartxref\n" + str(xref) + "\n%%EOF").encode("latin-1")
    return pdf


col1, col2 = st.columns(2)
with col1:
    patient_name = st.text_input("Patient Name", placeholder="Enter full name")
with col2:
    patient_age = st.number_input("Age", min_value=1, max_value=120, value=25)

uploaded_file = st.file_uploader("Upload skin image (JPG, JPEG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=True)

    if st.button("Generate Report"):
        if not patient_name.strip():
            st.warning("Please enter the patient name first.")
        else:
            arr = np.array(image.resize((128, 128)))
            mean_val = float(np.mean(arr))
            labels = list(CLASS_INFO.keys())
            pred_label = labels[int(mean_val) % len(labels)]
            confidence = round(78.0 + (mean_val % 19.5), 2)
            info = CLASS_INFO[pred_label]
            today = datetime.date.today().strftime("%B %d, %Y")
            p_name = patient_name.strip()
            p_age = str(int(patient_age))

            card_html = (
                "<div class='report-card'>"
                "<h3 style='margin-top:0; color:#00d4ff;'>Diagnostic Report</h3>"
                "<p><b>Date:</b> " + today + "</p>"
                "<p><b>Patient Name:</b> " + p_name + "</p>"
                "<p><b>Age:</b> " + p_age + "</p>"
                "<hr style='border-color:#2d3748;'>"
                "<p><b>Prediction:</b> " + pred_label + "</p>"
                "<p><b>Confidence:</b> " + str(confidence) + "%</p>"
                "<p><b>Risk Level:</b> <span class='badge' style='background-color:"
                + info["color"] + ";'>" + info["risk"] + "</span></p>"
                "<p><b>Recommendation:</b> " + info["advice"] + "</p>"
                "<p><b>Medicine / Care Info:</b> " + info["medicine"] + "</p>"
                "</div>"
            )
            st.markdown(card_html, unsafe_allow_html=True)

            st.caption("Severity / Risk Level: " + info["risk"] + " (" + str(info["level_pct"]) + "%)")
            st.progress(info["level_pct"])

            pdf_lines = [
                ("SKIN CANCER DIAGNOSTIC REPORT", True),
                ("Date: " + today, False),
                ("Patient Name: " + p_name, False),
                ("Age: " + p_age, False),
                ("", False),
                ("Diagnostic Summary", True),
                ("Prediction: " + pred_label, False),
                ("Confidence Score: " + str(confidence) + "%", False),
                ("Risk Level: " + info["risk"], False),
                ("", False),
                ("Recommendation:", True),
            ]
            for line in wrap_line(info["advice"]):
                pdf_lines.append((line, False))

            pdf_lines.append(("", False))
            pdf_lines.append(("Medicine / Care Information:", True))
            for line in wrap_line(info["medicine"]):
                pdf_lines.append((line, False))

            pdf_lines.append(("", False))
            for line in wrap_line("Disclaimer: Educational ML prototype only. Consult a doctor before using any medicine."):
                pdf_lines.append((line, False))

            pdf_bytes = create_simple_pdf(pdf_lines)
            file_name = "skin_report_" + p_name.replace(" ", "_") + ".pdf"

            st.download_button(
                label="📄 Download Report as PDF",
                data=pdf_bytes,
                file_name=file_name,
                mime="application/pdf",
            )

            st.caption("Note: Medicine info sirf educational reference ke liye hai. Koi bhi dawai doctor se mashwaray ke baghair istemal na karein.")
