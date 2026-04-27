import os
import streamlit as st
from tensorflow import keras


@st.cache_resource
def load_model():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(current_dir, "best_model_extended.keras")

    if not os.path.exists(model_path):
        raise FileNotFoundError(
            f"Model file not found at: {model_path}\n"
            "Place 'best_model_extended.keras' inside the model folder."
        )

    return keras.models.load_model(model_path)
