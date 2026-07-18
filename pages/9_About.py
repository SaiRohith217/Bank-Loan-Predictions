import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide"
)

st.title("🏦 Smart Banking Loan Analytics Dashboard")

st.markdown("---")

st.header("📌 Project Overview")

st.write("""
The **Smart Banking Loan Analytics Dashboard** is an end-to-end
Machine Learning project developed using **Python** and **Streamlit**.

It helps banks analyze customer loan applications,
perform exploratory data analysis,
train machine learning models,
compare multiple algorithms,
predict loan approvals,
and generate downloadable reports.
""")

st.markdown("---")

st.header("🎯 Project Objectives")

st.markdown("""
- Analyze banking customer data
- Perform Exploratory Data Analysis (EDA)
- Visualize important business insights
- Compare Machine Learning algorithms
- Predict Loan Approval
- Generate PDF Reports
- Help banks make better lending decisions
""")

st.markdown("---")

st.header("📊 Dashboard Features")

features = [
    "Dataset Upload",
    "Dataset Preview",
    "Interactive Filters",
    "Missing Value Analysis",
    "Duplicate Detection",
    "Statistical Summary",
    "Correlation Heatmap",
    "Interactive Charts",
    "Histogram",
    "Scatter Plot",
    "Box Plot",
    "Pie Chart",
    "Loan Purpose Analysis",
    "Property Area Analysis",
    "Income Analysis",
    "Machine Learning",
    "Model Comparison",
    "Prediction",
    "Risk Analysis",
    "EMI Calculator",
    "PDF Report Generation"
]

for feature in features:
    st.markdown(f"✅ {feature}")

st.markdown("---")

st.header("🤖 Machine Learning Algorithms")

algorithms = [
    "Logistic Regression",
    "Decision Tree",
    "Random Forest",
    "K-Nearest Neighbors (KNN)",
    "Support Vector Machine (SVM)"
]

for algo in algorithms:
    st.markdown(f"✔ {algo}")

st.markdown("---")

st.header("🛠 Technologies Used")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
### Programming

- Python

### Libraries

- Pandas
- NumPy
- Scikit-Learn
- Joblib
""")

with col2:
    st.markdown("""
### Visualization

- Streamlit
- Plotly
- Matplotlib
- Seaborn

### Reports

- ReportLab
""")

st.markdown("---")

st.header("📁 Project Structure")

st.code("""
Smart-Banking-Loan-Analytics

│

├── app.py

├── dataset/

├── models/

├── pages/

│     1_Home.py

│     2_Dataset.py

│     3_EDA.py

│     5_Model_Training.py

│     6_Model_Comparison.py

│     7_Prediction.py

│     8_Report.py

│     9_About.py

├── requirements.txt

└── style.css
""")

st.markdown("---")

st.header("📈 Business Applications")

st.markdown("""
- Loan Approval Prediction

- Credit Risk Assessment

- Banking Analytics

- Customer Segmentation

- Financial Data Visualization

- Banking Decision Support System
""")

st.markdown("---")

st.header("🚀 Future Improvements")

st.markdown("""
- Deep Learning Models

- XGBoost & LightGBM

- Real-time Database Integration

- User Authentication

- Cloud Deployment

- AI Chat Assistant

- Explainable AI (SHAP)

- Fraud Detection Module

- Email Notifications

- Interactive Admin Dashboard
""")

st.markdown("---")

st.header("👨‍💻 Developer")

st.success("Developed using Python, Machine Learning and Streamlit.")

st.info("""
You can customize this section with your:

• Name

• College

• GitHub

• LinkedIn

• Email

• Portfolio
""")

st.markdown("---")

st.header("🙏 Thank You")

st.write("""
Thank you for using the

🏦 Smart Banking Loan Analytics Dashboard

This project demonstrates the complete Machine Learning workflow,
from data analysis to model deployment.
""")