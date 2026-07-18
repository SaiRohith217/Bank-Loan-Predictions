import os
import joblib
import pandas as pd
import streamlit as st


BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


MODEL_PATH = os.path.join(
    BASE_DIR,
    "model.pkl"
)


DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "bank_loan_dataset.csv"
)



@st.cache_resource
def load_model():

    if not os.path.exists(MODEL_PATH):

        st.error(
            f"""
            ❌ Model file missing.

            Expected location:

            {MODEL_PATH}
            """
        )

        st.stop()


    return joblib.load(
        MODEL_PATH
    )



@st.cache_data
def load_dataset():

    if not os.path.exists(DATASET_PATH):

        st.error(
            f"""
            ❌ Dataset file missing.

            Expected location:

            {DATASET_PATH}
            """
        )

        st.stop()


    return pd.read_csv(
        DATASET_PATH
    )