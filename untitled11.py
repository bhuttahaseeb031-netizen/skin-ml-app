import streamlit as st
from PIL import Image
import numpy as np

# Page setup
st.set_page_config(page_title="Skin ML App", page_icon="🩺", layout="centered")

st.title("🩺 Skin Disease Classification App")
st.write("Apni skin ki image upload karein aur prediction dekhein.")

# Image uploader
uploaded_file = st.file_uploader("Image choose karein...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=True)

    # Prediction button
    if st.button("Analyze Image"):
        # TODO: Yahan apna trained ML/DL model load aur predict karein
        predicted_class = "Normal Skin (Sample Result)"
        confidence = 92.5

        # Note: Yahan triple quotes (""") sahi se band kiye gaye hain
        st.markdown(f"""
        <div style="padding: 15px; border-radius: 10px; background-color: #f0f2f6; color: #000000;">
            <h3>Result: {predicted_class}</h3>
            <p><strong>Confidence:</strong> {confidence:.2f}%</p>
        </div>
        """, unsafe_allow_html=True)
