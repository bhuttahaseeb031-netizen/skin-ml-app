import streamlit as st
from PIL import Image
import time

# 1. Page Configuration (Wide website layout)
st.set_page_config(
    page_title="DermaAI - Skin Disease Classifier",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Custom CSS (Website jaisa modern design)
st.markdown("""
<style>
    /* Main background aur padding */
    .main {
        background-color: #f8fafc;
    }
    
    /* Hero Banner */
    .hero-box {
        background: linear-gradient(135deg, #0f172a 0%, #0ea5e9 100%);
        padding: 40px 30px;
        border-radius: 16px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 10px 25px rgba(14, 165, 233, 0.2);
    }
    .hero-box h1 {
        font-size: 2.5rem;
        font-weight: 800;
        margin-bottom: 10px;
        color: #ffffff;
    }
    .hero-box p {
        font-size: 1.1rem;
        color: #e2e8f0;
        margin: 0;
    }

    /* Info / Feature Cards */
    .card {
        background: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.04);
        margin-bottom: 20px;
    }
    
    /* Result Card */
    .result-card {
        background: #ffffff;
        padding: 24px;
        border-radius: 14px;
        border-left: 6px solid #0ea5e9;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.06);
        margin-top: 15px;
    }
    .badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        background-color: #e0f2fe;
        color: #0369a1;
        font-weight: 600;
        font-size: 0.85rem;
        margin-bottom: 10px;
    }

    /* Analyze Button Styling */
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #0284c7, #0ea5e9);
        color: white;
        font-weight: 600;
        font-size: 1rem;
        padding: 0.65rem 1.2rem;
        border: none;
        border-radius: 10px;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #0369a1, #0284c7);
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(2, 132, 199, 0.3);
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #64748b;
        font-size: 0.85rem;
        margin-top: 50px;
        padding-top: 20px;
        border-top: 1px solid #e2e8f0;
    }
</style>
""", unsafe_allow_html=True)

# 3. Sidebar Navigation / Info
with st.sidebar:
    st.markdown("## 🩺 DermaAI")
    st.caption("AI-Powered Skin Analysis Tool")
    st.divider()
    
    st.markdown("### 📌 How to Use")
    st.markdown("""
    1. Saaf aur bright light mein skin ki photo lein.
    2. **Upload** button se image select karein.
    3. **Analyze Image** par click karein.
    """)
    
    st.divider()
    st.warning("**Medical Disclaimer:** Ye tool sirf educational aur demonstration purpose ke liye hai. Exact diagnosis ke liye kisi dermatologist se zaroor mashwara karein.")

# 4. Hero Section
st.markdown("""
<div class="hero-box">
    <h1>🩺 DermaAI — Skin Disease Classifier</h1>
    <p>Apni skin ki image upload karein aur instant AI-based preliminary analysis hasil karein.</p>
</div>
""", unsafe_allow_html=True)

# 5. Main 2-Column Layout
col1, col2 = st.columns([1.1, 1], gap="large")

with col1:
    st.markdown("### 📤 1. Upload Skin Image")
    uploaded_file = st.file_uploader(
        "Supported formats: JPG, JPEG, PNG",
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed"
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image Preview", use_container_width=True)
    else:
        st.markdown("""
        <div class="card" style="text-align: center; color: #64748b; padding: 40px 20px;">
            <h3>🖼️ No Image Selected</h3>
            <p>Upar diye gaye box se JPG ya PNG image upload karein.</p>
        </div>
        """, unsafe_allow_html=True)

with col2:
    st.markdown("### 🔍 2. Analysis & Results")
    
    if uploaded_file is not None:
        analyze_btn = st.button("🚀 Analyze Image")
        
        if analyze_btn:
            with st.spinner("AI model image ko analyze kar raha hai..."):
                time.sleep(1.5)  # Demo delay; apna real model yahan run karein
                
                # TODO: Yahan apna trained ML/DL model prediction lagayein
                predicted_class = "Normal Skin (Sample Result)"
                confidence = 92.5
                recommendation = "Koi major issue detect nahi hua. Rozana moisturizer aur sunscreen ka istemal karein."

            st.markdown(f"""
            <div class="result-card">
                <span class="badge">Analysis Complete</span>
                <h2 style="margin: 0; color: #0f172a;">{predicted_class}</h2>
                <p style="color: #475569; margin-top: 8px;"><strong>Recommendation:</strong> {recommendation}</p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("#### Confidence Score")
            st.progress(int(confidence))
            st.write(f"**Model Confidence:** {confidence:.2f}%")
    else:
        st.info("Analysis dekhne ke liye pehle left side par apni skin ki image upload karein.")

    # Quick Features Section
    st.markdown("### ✨ Key Features")
    f1, f2 = st.columns(2)
    with f1:
        st.markdown("""
        <div class="card">
            <strong>⚡ Fast Results</strong><br>
            <small style="color:#64748b;">Seconds mein instant scan</small>
        </div>
        """, unsafe_allow_html=True)
    with f2:
        st.markdown("""
        <div class="card">
            <strong>🔒 Private</strong><br>
            <small style="color:#64748b;">Images save nahi ki jatin</small>
        </div>
        """, unsafe_allow_html=True)

# 6. Footer
st.markdown("""
<div class="footer">
    © 2026 DermaAI Skin ML App • Built with Streamlit & Machine Learning
</div>
""", unsafe_allow_html=True)
