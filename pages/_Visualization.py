import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Visualizations", page_icon="📈", layout="wide")

st.title("📈 Interactive Visualizations")

if "df" not in st.session_state:

    st.warning("Upload Dataset First.")

    st.stop()

df = st.session_state["df"]

numeric = df.select_dtypes(include="number").columns

chart = st.sidebar.selectbox(
    "Select Chart",
    [
        "Histogram",
        "Box Plot",
        "Scatter Plot",
        "Line Chart",
        "Bar Chart"
    ]
)

if chart == "Histogram":

    col = st.selectbox("Column", numeric)

    fig = px.histogram(df, x=col)

    st.plotly_chart(fig, use_container_width=True)

elif chart == "Box Plot":

    col = st.selectbox("Column", numeric)

    fig = px.box(df, y=col)

    st.plotly_chart(fig, use_container_width=True)

elif chart == "Scatter Plot":

    x = st.selectbox("X", numeric)

    y = st.selectbox("Y", numeric)

    fig = px.scatter(df, x=x, y=y)

    st.plotly_chart(fig, use_container_width=True)

elif chart == "Line Chart":

    col = st.selectbox("Column", numeric)

    fig = px.line(df, y=col)

    st.plotly_chart(fig, use_container_width=True)

elif chart == "Bar Chart":

    col = st.selectbox("Column", numeric)

    fig = px.bar(df, x=df.index, y=col)

    st.plotly_chart(fig, use_container_width=True)