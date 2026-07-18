import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from config import load_model, load_dataset



st.set_page_config(
    page_title="Predictive Analytics",
    page_icon="🔮",
    layout="wide"
)


st.title("🔮 Predictive Analytics")


model = load_model()

df = load_dataset()



target = "LoanStatus"



X = df.drop(
    columns=[
        "LoanStatus",
        "CustomerID",
        "FullName"
    ]
)



features = X.columns



st.sidebar.header(
    "Applicant Details"
)



input_data = {}



for col in features:


    if df[col].dtype == "object":

        input_data[col] = st.sidebar.selectbox(
            col,
            df[col].unique()
        )


    else:

        input_data[col] = st.sidebar.number_input(
            col,
            float(df[col].min()),
            float(df[col].max()),
            float(df[col].mean())
        )



input_df = pd.DataFrame(
    [input_data]
)



st.subheader(
    "Applicant Data"
)

st.dataframe(
    input_df
)



if st.button(
    "Predict Loan Status"
):


    result = model.predict(
        input_df
    )[0]


    probability = max(
        model.predict_proba(input_df)[0]
    ) * 100



    risk = 100 - probability



    c1,c2,c3 = st.columns(3)


    c1.metric(
        "Prediction",
        result
    )


    c2.metric(
        "Confidence",
        f"{probability:.2f}%"
    )


    c3.metric(
        "Risk Score",
        f"{risk:.2f}%"
    )



    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=risk,
            title={
                "text":"Risk Score"
            },
            gauge={
                "axis":{
                    "range":[0,100]
                }
            }
        )
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )