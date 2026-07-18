import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Diagnostic Analytics", layout="wide")
st.title("🔍 Diagnostic Analytics")

if "df" not in st.session_state:
    st.error("Please upload the dataset first.")
    st.stop()

df = st.session_state["df"]

num_cols = df.select_dtypes(include=np.number).columns.tolist()
cat_cols = df.select_dtypes(exclude=np.number).columns.tolist()

st.subheader("Correlation Analysis")
if len(num_cols) >= 2:
    fig, ax = plt.subplots(figsize=(10,6))
    sns.heatmap(df[num_cols].corr(), annot=True, cmap="coolwarm", ax=ax)
    st.pyplot(fig)

st.subheader("Relationship Between Variables")
if len(num_cols) >= 2:
    x = st.selectbox("Select X-axis", num_cols)
    y = st.selectbox("Select Y-axis", num_cols, index=min(1,len(num_cols)-1))
    color = "LoanStatus" if "LoanStatus" in df.columns else None
    st.plotly_chart(px.scatter(df, x=x, y=y, color=color,
                               title=f"{x} vs {y}"), use_container_width=True)

if cat_cols and num_cols:
    st.subheader("Category vs Numeric")
    cat = st.selectbox("Category", cat_cols)
    num = st.selectbox("Numeric", num_cols)
    st.plotly_chart(px.box(df, x=cat, y=num,
                           color="LoanStatus" if "LoanStatus" in df.columns else None),
                    use_container_width=True)

if "LoanStatus" in df.columns and "CreditScore" in df.columns:
    approved = df[df["LoanStatus"]=="Approved"]["CreditScore"].mean()
    rejected = df[df["LoanStatus"]=="Rejected"]["CreditScore"].mean() if (df["LoanStatus"]=="Rejected").any() else None
    st.subheader("Insights")
    st.info(f"Average Credit Score (Approved): {approved:.1f}")
    if rejected is not None:
        st.info(f"Average Credit Score (Rejected): {rejected:.1f}")
        if approved > rejected:
            st.success("Higher credit scores are associated with loan approvals.")

st.subheader("Distribution Comparison")
if num_cols:
    col = st.selectbox("Distribution Column", num_cols, key="dist")
    fig, ax = plt.subplots(figsize=(8,4))
    sns.violinplot(data=df, y=col, x="LoanStatus" if "LoanStatus" in df.columns else None, ax=ax)
    st.pyplot(fig)

st.success("Diagnostic analysis helps explain WHY outcomes occurred.")
