import streamlit as st
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier

st.set_page_config(page_title="Model Training", layout="wide")
st.title("🤖 Model Training")

if "df" not in st.session_state:
    st.error("Upload dataset first.")
    st.stop()

df = st.session_state["df"]

target = st.selectbox("Target Column", df.columns, index=df.columns.get_loc("LoanStatus") if "LoanStatus" in df.columns else len(df.columns)-1)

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
    "Random Forest": RandomForestClassifier(n_estimators=200, random_state=42),
    "KNN": KNeighborsClassifier()
}

choice = st.selectbox("Model", list(models.keys()))

if st.button("Train Model"):
    X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

    pipe = Pipeline([
        ("prep", pre),
        ("model", models[choice])
    ])

    pipe.fit(X_train,y_train)
    pred = pipe.predict(X_test)

    st.success("Training Complete")
    st.metric("Accuracy", f"{accuracy_score(y_test,pred):.2%}")

    st.subheader("Classification Report")
    st.text(classification_report(y_test,pred))

    st.subheader("Confusion Matrix")
    st.write(pd.DataFrame(confusion_matrix(y_test,pred)))

    joblib.dump(pipe,"models/loan_model.pkl")
    st.success("Saved to models/loan_model.pkl")
