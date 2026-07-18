import streamlit as st

st.title("🏦 Smart Banking Analytics Dashboard")

st.image(
    "https://images.unsplash.com/photo-1554224155-6726b3ff858f?w=1200",
    use_container_width=True,
)

st.markdown("---")

st.header("Project Overview")

st.write("""
This project helps banks analyze customer loan applications
using Exploratory Data Analysis (EDA) and Machine Learning.

### Features

✔ Loan Approval Prediction

✔ Customer Analytics

✔ Interactive Dashboard

✔ Data Visualization

✔ Machine Learning

✔ PDF Report

✔ Risk Analysis
""")

st.markdown("---")

col1,col2,col3,col4=st.columns(4)

col1.metric("Customers","5000+")
col2.metric("Loans","4200")
col3.metric("Approval Rate","82%")
col4.metric("Models","5")