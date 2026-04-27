import streamlit as st
from PIL import Image

from config.styles import CUSTOM_CSS
from config.constants import DISEASE_INFO
from model.model_loader import load_model
from utils.preprocessing import preprocess_image
from utils.validation import is_valid_prediction
import numpy as np

st.set_page_config(
    page_title="Retinal OCT Disease Detection",
    page_icon="👁️",
    layout="wide"
)

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

st.markdown('<h1 class="main-header">👁️ Retinal OCT Disease Detection</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Advanced deep learning system for retinal OCT analysis</p>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### ℹ️ About the System")
    st.markdown("""
    <div class="info-box">
    This system analyzes retinal OCT images using deep learning.
    <br><br>
    <b>Detectable Conditions:</b>
    <ul>
        <li>🔴 CNV</li>
        <li>🟠 DME</li>
        <li>🟡 Drusen</li>
        <li>🟢 Normal</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### ⚠️ Medical Disclaimer")
    st.markdown("""
    <div class="info-box">
    This tool is for educational and research purposes only.
    Always consult a certified ophthalmologist.
    </div>
    """, unsafe_allow_html=True)

model = load_model()

uploaded_file = st.file_uploader(
    "Upload retinal OCT image (JPEG/PNG)",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    image = Image.open(uploaded_file)

    col1, col2 = st.columns(2)

    with col1:
        st.image(image, caption="Uploaded OCT Scan", use_container_width=True)

    with col2:
        processed = preprocess_image(image)
        preds = model.predict(processed, verbose=0)[0]

        class_names = list(DISEASE_INFO.keys())
        idx = np.argmax(preds)

        results = {
            "predicted_class": class_names[idx],
            "confidence": preds[idx] * 100,
            "all_probabilities": {
                class_names[i]: preds[i] * 100 for i in range(len(class_names))
            }
        }

        if not is_valid_prediction(results):
            st.error(
                "⚠️ The image could not be confidently analyzed as a retinal OCT scan.\n\n"
                "Please upload a clear retinal OCT image."
            )
            st.stop()

        disease = DISEASE_INFO[results["predicted_class"]]

        st.markdown(
            f"""
            <div class="info-box">
            <h2 style="color:{disease['color']}">{disease['icon']} {disease['full_name']}</h2>
            <h1 style="color:{disease['color']}">{results['confidence']:.2f}%</h1>
            <p>{disease['description']}</p>
            <b>Severity:</b> {disease['severity']}
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("### 📊 Probability Distribution")
    for cls, prob in results["all_probabilities"].items():
        st.progress(int(prob), text=f"{cls}: {prob:.2f}%")

else:
    st.info("⬆️ Upload a retinal OCT image to begin analysis.")

