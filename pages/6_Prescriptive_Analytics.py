import streamlit as st
import pandas as pd

from config import load_model, load_dataset



st.set_page_config(
    page_title="Prescriptive Analytics",
    page_icon="🧠",
    layout="wide"
)


st.title(
    "🧠 Prescriptive Analytics"
)



model = load_model()

df = load_dataset()



features = df.drop(
    columns=[
        "LoanStatus",
        "CustomerID",
        "FullName"
    ]
).columns



data = {}



for col in features:


    if df[col].dtype=="object":

        data[col]=st.sidebar.selectbox(
            col,
            df[col].unique()
        )


    else:

        data[col]=st.sidebar.number_input(
            col,
            float(df[col].min()),
            float(df[col].max()),
            float(df[col].mean())
        )



input_df = pd.DataFrame(
    [data]
)



prediction = model.predict(
    input_df
)[0]



confidence = max(
    model.predict_proba(input_df)[0]
)*100


risk = 100-confidence



st.metric(
    "Risk Score",
    f"{risk:.2f}%"
)



st.subheader(
    "AI Recommendation"
)



if prediction=="Approved":

    st.success(
        """
        ✅ Recommendation:

        Loan can be approved.

        Maintain regular monitoring.
        """
    )


else:

    st.error(
        """
        ⚠️ Recommendation:

        Additional verification required.

        Improve applicant risk factors.
        """
    )