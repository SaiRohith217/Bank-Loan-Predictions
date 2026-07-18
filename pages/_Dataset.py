import streamlit as st
import pandas as pd

st.set_page_config(page_title="Dataset", layout="wide")

st.title("📂 Upload Banking Dataset")

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

# Load once and save in session
if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.session_state.df = df

# Display dataset if available
if "df" in st.session_state:

    df = st.session_state.df

    st.success("Dataset Loaded Successfully")

    st.write(df.head())

    st.write(df.shape)

    st.dataframe(df)

else:

    st.warning("Please upload a dataset.")