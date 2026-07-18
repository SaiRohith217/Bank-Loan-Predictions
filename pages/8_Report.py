import streamlit as st
import pandas as pd
import joblib
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import tempfile
import os

st.set_page_config(page_title="Loan Report", layout="wide")
st.title("📄 Loan Report Generator")

try:
    model = joblib.load("models/loan_model.pkl")
except Exception:
    st.error("Please train the model first.")
    st.stop()

if "df" not in st.session_state:
    st.error("Upload dataset first.")
    st.stop()

df = st.session_state["df"]

target = "LoanStatus" if "LoanStatus" in df.columns else df.columns[-1]
feature_df = df.drop(columns=[target])

inputs = {}
st.subheader("Applicant Information")

for col in feature_df.columns:
    if pd.api.types.is_numeric_dtype(feature_df[col]):
        inputs[col] = st.number_input(col, value=float(feature_df[col].median()))
    else:
        inputs[col] = st.selectbox(col, feature_df[col].dropna().astype(str).unique())

if st.button("Generate Report"):
    sample = pd.DataFrame([inputs])
    prediction = model.predict(sample)[0]

    styles = getSampleStyleSheet()

    fd, pdf_path = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)

    doc = SimpleDocTemplate(pdf_path)

    story = [
        Paragraph("<b>Smart Banking Loan Analytics Report</b>", styles["Title"]),
        Paragraph("<br/>", styles["Normal"]),
        Paragraph(f"<b>Prediction:</b> {prediction}", styles["Heading2"]),
        Paragraph("<br/>Applicant Details", styles["Heading2"])
    ]

    for k, v in inputs.items():
        story.append(Paragraph(f"{k}: {v}", styles["Normal"]))

    story.append(Paragraph("<br/>Generated using Streamlit Banking Analytics Dashboard", styles["Italic"]))

    doc.build(story)

    with open(pdf_path, "rb") as f:
        st.download_button(
            "📥 Download PDF Report",
            f.read(),
            file_name="Loan_Report.pdf",
            mime="application/pdf"
        )

    os.remove(pdf_path)
