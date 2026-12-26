import streamlit as st
from PIL import Image
import numpy as np
import datetime

# Page Configuration
st.set_page_config(
    page_title="Skin Disease & Cancer Diagnostic App",
    page_icon="🩺",
    layout="centered"
)

# Dark Mode Custom CSS
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }
    .main-title {
        text-align: center;
        color: #00d4ff;
        font-size: 2.2rem;
        font-weight: bold;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        text-align: center;
        color: #a0aec0;
        font-size: 1rem;
        margin-bottom: 2rem;
    }
    .report-card {
        background-color: #1a1f2c;
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #00d4ff;
        margin-top: 20px;
    }
    .stButton>button {
        background-color: #00d4ff;
        color: #0e1117;
        font-weight: bold;
        border-radius: 8px;
        width: 100%;
        padding: 0.6rem;
        border: none;
    }
    .stButton>button:hover {
        background-color: #00a3cc;
        color: #ffffff;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Header
st.markdown('<div class="main-title">🩺 Skin Cancer Diagnostic System</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Upload a skin lesion image to generate a diagnostic report</div>', unsafe_allow_html=True)

# Class Labels (Fixed - No Unterminated Strings)
CLASS_INFO = {
    "Benign Mole / Mild": {
        "risk": "Low Risk",
        "advice": "Monitor regularly for any changes in size, shape, or color. Consult a dermatologist if it grows or bleeds."
    },
    "Actinic Keratosis": {
        "risk": "Moderate Risk",
        "advice": "Often caused by sun exposure. Please schedule a check-up with a dermatologist for evaluation."
    },
    "Basal Cell Carcinoma": {
        "risk": "High Risk",
        "advice": "Seek prompt medical advice from a dermatologist for a proper biopsy and treatment plan."
    },
    "Melanoma": {
        "risk": "Critical Risk",
        "advice": "Immediate consultation with a skin specialist/oncologist is strongly recommended."
    }
}

# Patient Details
st.subheader("1. Patient Information")
col1, col2 = st.columns(2)
with col1:
    patient_name = st.text_input("Patient Name", placeholder="Enter full name")
with col2:
    patient_age = st.number_input("Age", min_value=1, max_value=120, value=25)

# Image Upload
st.subheader("2. Upload Skin Image")
uploaded_file = st.file_uploader("Choose an image (JPG, JPEG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Skin Image", use_container_width=True)

    if st.button("Analyze Image & Generate Report"):
        if not patient_name.strip():
            st.warning("Please enter the patient name before generating the report.")
        else:
            # Dummy/Placeholder Prediction Logic
            # (Yahan aap apna loaded .pkl ya .h5 model prediction code laga sakte hain)
            img_array = np.array(image.resize((128, 128)))
            mean_val = float(np.mean(img_array))

            classes = list(CLASS_INFO.keys())
            predicted_class = classes[int(mean_val) % len(classes)]
            confidence = round(78.5 + (mean_val % 19.0), 2)

            info = CLASS_INFO[predicted_class]
            report_date = datetime.date.today().strftime("%B %d, %Y")

            # Diagnostic Report Output
            st.markdown(
                f"""
                <div class="report-card">
                    <h3 style="color:#00d4ff; margin-top:0;">Diagnostic Report</h3>
                    <p><strong>Date
