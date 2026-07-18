import streamlit as st
import plotly.express as px

from config import load_dataset



st.set_page_config(
    page_title="Executive Dashboard",
    page_icon="📊",
    layout="wide"
)



st.title(
    "📊 Executive Dashboard"
)



df = load_dataset()



total = len(df)


approved = (
    df["LoanStatus"]
    =="Approved"
).sum()



rate = (
    approved/total
)*100



c1,c2,c3 = st.columns(3)



c1.metric(
    "Total Applications",
    total
)


c2.metric(
    "Approved Loans",
    approved
)


c3.metric(
    "Approval Rate",
    f"{rate:.2f}%"
)



st.divider()



fig = px.pie(

    df,

    names="LoanStatus",

    title="Loan Status Distribution"

)


st.plotly_chart(
    fig,
    use_container_width=True
)



fig2 = px.histogram(

    df,

    x="CreditScore",

    title="Credit Score Distribution"

)


st.plotly_chart(
    fig2,
    use_container_width=True
)



st.subheader(
    "Dataset Preview"
)


st.dataframe(
    df,
    use_container_width=True
)