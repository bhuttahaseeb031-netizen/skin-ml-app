import streamlit as st
import numpy as np
import pandas as pd
from PIL import Image
import cv2
import os

# --- Page Config ---
st.set_page_config(
    page_title="Skin Cancer Detection App",
    page_icon="🩺",
    layout="centered"
)

# --- Dark Mode Custom CSS ---
st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }
    .title-box {
        background: linear-gradient(90deg, #1f2937, #111827);
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #374151;
        text-align: center;
        margin-bottom: 20px;
    }
    .result-card {
        background-color: #161b22;
        padding: 18px;
        border-radius: 10px;
        border-left: 5px solid #00d4ff;
        margin-top: 15px;
    }
    .error-card {
        background-color: #2c1518;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #ff4b4b;
        margin-top: 15px;
    }
    </style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown("""
    <div class="title-box">
        <h1>🩺 Skin Cancer Detection System</h1>
        <p style="color: #9ca3af; margin: 0;">Upload a clear skin lesion image for analysis</p>
    </div>
""", unsafe_allow_html=True)

# --- Patient Info ---
patient_name = st.text_input("Patient Name (Optional)", placeholder="Enter patient name...")

# --- Helper: Check if Image is Actually Skin ---
def is_skin_image(pil_img, min_skin_ratio=0.35):
    """
    Checks if the uploaded image predominantly contains human skin tones
    using YCrCb and HSV color spaces.
    """
    img_rgb = np.array(pil_img.convert("RGB"))
    img_ycrcb = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2YCrCb)
    img_hsv = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2HSV)

    # Skin tone range in YCrCb
    lower_ycrcb = np.array([0, 133, 77], dtype=np.uint8)
    upper_ycrcb = np.array([255, 173, 127], dtype=np.uint8)
    mask_ycrcb = cv2.inRange(img_ycrcb, lower_ycrcb, upper_ycrcb)

    # Skin tone range in HSV
    lower_hsv = np.array([0, 15, 40], dtype=np.uint8)
    upper_hsv = np.array([25, 255, 255], dtype=np.uint8)
    mask_hsv = cv2.inRange(img_hsv, lower_hsv, upper_hsv)

    # Combine masks
    skin_mask = cv2.bitwise_or(mask_ycrcb, mask_hsv)
    skin_ratio = np.count_nonzero(skin_mask) / skin_mask.size

    return skin_ratio >= min_skin_ratio, skin_ratio

# --- Helper: Basic Lesion Analysis (Replace with your trained model if available) ---
def analyze_lesion(pil_img):
    img = np.array(pil_img.convert("RGB").resize((224, 224)))
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

    # Dark pixel ratio & color variance as simple risk indicators
    dark_ratio = np.mean(gray < 100)
    color_std = np.mean(np.std(img, axis=(0, 1)))

    # Demo scoring (Replace this block with model.predict() when you upload your .pkl/.h5)
    risk_score = min(max((dark_ratio * 1.4 + (color_std / 120.0)) * 50, 5.0), 95.0)
    if risk_score >= 60:
        label = "High Risk (Suspicious Lesion - Melanoma Check Recommended)"
        color = "#ff4b4b"
    elif risk_score >= 35:
        label = "Moderate Risk (Monitor Changes)"
        color = "#f59e0b"
    else:
        label = "Low Risk (Likely Benign)"
        color = "#10b981"

    return label, risk_score, color

# --- Optional: Load GroundTruth.csv if present ---
ground_truth = None
if os.path.exists("GroundTruth.csv"):
    ground_truth = pd.read_csv("GroundTruth.csv")

# --- File Uploader ---
uploaded_file = st.file_uploader(
    "Upload Skin / Lesion Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=True)

    with st.spinner("Checking image validity..."):
        valid_skin, skin_ratio = is_skin_image(image)

    if not valid_skin:
        st.markdown(f"""
            <div class="error-card">
                <h4 style="color:#ff4b4b; margin:0;">⚠️ Invalid Image Detected</h4>
                <p style="margin:6px 0 0 0;">
                    Yeh image skin/lesion ki nahi lag rahi (skin coverage: <b>{skin_ratio*100:.1f}%</b>).<br>
                    Please sirf clear skin cancer / mole / lesion ki close-up photo upload karein.
                </p>
            </div>
        """, unsafe_allow_html=True)
    else:
        st.success(f"✅ Valid skin image detected (Skin coverage: {skin_ratio*100:.1f}%)")

        if st.button("🔍 Analyze Skin Image"):
            label, score, color = analyze_lesion(image)

            # Check if filename matches GroundTruth.csv (for dataset demo)
            gt_info = ""
            if ground_truth is not None and "image" in ground_truth.columns:
                base_name = os.path.splitext(uploaded_file.name)[0]
                match = ground_truth[ground_truth["image"] == base_name]
                if not match.empty:
                    gt_info = "<br><small style='color:#9ca3af;'>Matched record found in GroundTruth.csv</small>"

            st.markdown(f"""
                <div class="result-card" style="border-left-color:{color};">
                    <h3 style="margin-top:0; color:{color};">{label}</h3>
                    <p><b>Patient:</b> {patient_name if patient_name else "Not specified"}</p>
                    <p><b>Estimated Risk Score:</b> {score:.1f}%</p
