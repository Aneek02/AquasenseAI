"""
=============================================================================
Water Pollution Level & Potability Prediction - Model Training Script
=============================================================================
This script trains a Machine Learning model to predict whether water is safe
for human consumption (Potable: 1) or unsafe/polluted (Not Potable: 0) based
on 9 water quality metrics:
  1. pH (0 - 14)
  2. Hardness (mg/L)
  3. Solids (Total Dissolved Solids - TDS in ppm)
  4. Chloramines (ppm)
  5. Sulfate (mg/L)
  6. Conductivity (μS/cm)
  7. Organic Carbon (ppm)
  8. Trihalomethanes (μg/L)
  9. Turbidity (NTU)
=============================================================================
"""

import os
import joblib
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix

def train():
    # 1. Define file paths
    data_path = os.path.join(os.path.dirname(__file__), "data", "water_potability.csv")
    models_dir = os.path.join(os.path.dirname(__file__), "models")
    os.makedirs(models_dir, exist_ok=True)
    model_output_path = os.path.join(models_dir, "water_potability_model.joblib")

    print(f"[*] Loading dataset from: {data_path}")
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Dataset not found at {data_path}. Please check the path.")

    df = pd.read_csv(data_path)
    print(f"[+] Dataset loaded successfully! Shape: {df.shape[0]} rows, {df.shape[1]} columns")
    
    # 2. Inspect missing values
    print("\n--- Missing Values Count per Feature ---")
    print(df.isnull().sum())

    # 3. Separate Features (X) and Target Label (y)
    # Features (X): The 9 water chemical/physical measurements
    # Target (y): Potability (0 = Non-potable/polluted, 1 = Potable/safe)
    target_column = "Potability"
    X = df.drop(columns=[target_column])
    y = df[target_column]

    # 4. Train-Test Split (80% for training, 20% for testing)
    # stratify=y ensures both train and test sets have the same proportion of 0s and 1s
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"\n[+] Data split completed: {len(X_train)} training samples, {len(X_test)} testing samples")

    # 5. Build an End-to-End ML Pipeline
    # - SimpleImputer: Fills missing (NaN) values with the median of each column.
    # - StandardScaler: Standardizes features to mean=0, variance=1 for stability.
    # - RandomForestClassifier: An ensemble of decision trees that handles non-linear relationships.
    pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("classifier", RandomForestClassifier(n_estimators=150, max_depth=12, random_state=42))
    ])

    print("\n[*] Training the Random Forest model on training data...")
    pipeline.fit(X_train, y_train)
    print("[+] Model training complete!")

    # 6. Evaluate on Unseen Test Data
    y_pred = pipeline.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"\n==========================================")
    print(f"  Test Accuracy: {accuracy * 100:.2f}%")
    print(f"==========================================")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=["Not Potable (0)", "Potable (1)"]))

    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    # 7. Save the trained pipeline to disk
    joblib.dump(pipeline, model_output_path)
    print(f"\n[+] Trained pipeline saved to: {model_output_path}")

if __name__ == "__main__":
    train()
