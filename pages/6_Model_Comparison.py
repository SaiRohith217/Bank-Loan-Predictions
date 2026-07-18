import streamlit as st
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB

st.set_page_config(page_title="Model Comparison", layout="wide")
st.title("📊 Model Comparison")

if "df" not in st.session_state:
    st.error("Upload dataset first.")
    st.stop()

df = st.session_state["df"]

target = "LoanStatus" if "LoanStatus" in df.columns else df.columns[-1]

X = df.drop(columns=[target])
y = df[target]

num_cols = X.select_dtypes(include="number").columns
cat_cols = X.select_dtypes(exclude="number").columns

pre = ColumnTransformer([
    ("num", SimpleImputer(strategy="median"), num_cols),
    ("cat", Pipeline([
        ("imp", SimpleImputer(strategy="most_frequent")),
        ("oh", OneHotEncoder(handle_unknown="ignore"))
    ]), cat_cols)
])

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(random_state=42),
    "KNN": KNeighborsClassifier(),
    "SVM": SVC(),
}

X_train,X_test,y_train,y_test = train_test_split(
    X,y,test_size=0.2,random_state=42
)

rows=[]

for name,model in models.items():

    pipe=Pipeline([
        ("prep",pre),
        ("model",model)
    ])

    pipe.fit(X_train,y_train)
    pred=pipe.predict(X_test)

    rows.append({
        "Model":name,
        "Accuracy":accuracy_score(y_test,pred),
        "Precision":precision_score(y_test,pred,average="weighted"),
        "Recall":recall_score(y_test,pred,average="weighted"),
        "F1 Score":f1_score(y_test,pred,average="weighted")
    })

result=pd.DataFrame(rows).sort_values(
    "Accuracy",
    ascending=False
)

st.subheader("Performance Comparison")

st.dataframe(result,use_container_width=True)

best=result.iloc[0]

st.success(
    f"🏆 Best Model : {best['Model']} ({best['Accuracy']:.2%})"
)

st.bar_chart(
    result.set_index("Model")[["Accuracy","F1 Score"]]
)
