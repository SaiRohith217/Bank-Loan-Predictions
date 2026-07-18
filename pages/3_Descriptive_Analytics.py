import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title='Descriptive Analytics',layout='wide')
st.title('📊 Descriptive Analytics')
if 'df' not in st.session_state:
    st.error('Upload dataset first')
    st.stop()
df=st.session_state['df']
st.dataframe(df.head(),use_container_width=True)
c1,c2,c3,c4=st.columns(4)
c1.metric('Rows',len(df))
c2.metric('Columns',len(df.columns))
c3.metric('Missing',int(df.isnull().sum().sum()))
c4.metric('Duplicates',int(df.duplicated().sum()))
st.dataframe(df.describe(include='all'),use_container_width=True)
num=df.select_dtypes(include=np.number)
if not num.empty:
    col=st.selectbox('Histogram',num.columns)
    st.plotly_chart(px.histogram(df,x=col),use_container_width=True)
    fig,ax=plt.subplots(figsize=(10,6))
    sns.heatmap(num.corr(),annot=True,cmap='coolwarm',ax=ax)
    st.pyplot(fig)
if 'LoanStatus' in df.columns:
    st.plotly_chart(px.pie(df,names='LoanStatus',hole=0.4),use_container_width=True)
