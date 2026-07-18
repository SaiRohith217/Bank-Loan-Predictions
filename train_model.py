import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


# -------------------------------
# Load Dataset
# -------------------------------

BASE_PATH = r"C:\Users\rohit\OneDrive\Desktop\CreditCardFraudDetection"


DATA_PATH = os.path.join(
    BASE_PATH,
    "dataset",
    "bank_loan_dataset.csv"
)


print("Loading dataset...")
print(DATA_PATH)


df = pd.read_csv(
    DATA_PATH
)


print("\nDataset Loaded Successfully")
print(df.head())

print("\nColumns:")
print(df.columns)



# -------------------------------
# Data Cleaning
# -------------------------------

# Remove unnecessary columns

df = df.drop(
    columns=[
        "CustomerID",
        "FullName"
    ]
)



# -------------------------------
# Target Selection
# -------------------------------

target = "LoanStatus"



X = df.drop(
    columns=[target]
)


y = df[target]



# -------------------------------
# Feature Separation
# -------------------------------

categorical_features = X.select_dtypes(
    include="object"
).columns


numerical_features = X.select_dtypes(
    exclude="object"
).columns



print("\nCategorical Features:")
print(categorical_features)


print("\nNumerical Features:")
print(numerical_features)



# -------------------------------
# Preprocessing
# -------------------------------

preprocessor = ColumnTransformer(

    transformers=[

        (
            "numeric",
            StandardScaler(),
            numerical_features
        ),


        (
            "categorical",
            OneHotEncoder(
                handle_unknown="ignore"
            ),
            categorical_features
        )

    ]

)



# -------------------------------
# Model
# -------------------------------

model = Pipeline(

    steps=[

        (
            "preprocessor",
            preprocessor
        ),


        (
            "classifier",
            RandomForestClassifier(

                n_estimators=100,

                random_state=42,

                class_weight="balanced"

            )
        )

    ]

)



# -------------------------------
# Train Test Split
# -------------------------------

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.2,

    random_state=42,

    stratify=y

)



# -------------------------------
# Training
# -------------------------------

print("\nTraining Model...")

model.fit(
    X_train,
    y_train
)



# -------------------------------
# Evaluation
# -------------------------------

prediction = model.predict(
    X_test
)


accuracy = accuracy_score(
    y_test,
    prediction
)


print("\nAccuracy:")
print(accuracy)


print("\nClassification Report:")
print(
    classification_report(
        y_test,
        prediction
    )
)



# -------------------------------
# Save Model
# -------------------------------

MODEL_PATH = os.path.join(
    BASE_PATH,
    "model.pkl"
)


joblib.dump(
    model,
    MODEL_PATH
)


print("\n✅ model.pkl created successfully")
print(MODEL_PATH)