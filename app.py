import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Smart Banking Analytics",
    page_icon="🏦",
    layout="wide",
)

# Load CSS
def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# Header
st.title("🏦 Smart Banking Loan Analytics Dashboard")
st.markdown(
    """
Welcome to the **Smart Banking Analytics Dashboard**.

Use the **sidebar** to navigate through:

- 🏠 Home
- 📂 Dataset
- 📊 EDA
- 📈 Visualizations
- 🤖 Model Training
- 📉 Model Comparison
- 🔮 Prediction
- 📄 Report
- ℹ️ About
"""
)

st.info("Select a page from the sidebar to begin.")