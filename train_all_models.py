"""
=============================================================================
Unified Trainer for Water Resource Management System
=============================================================================
Trains models for all 3 sub-problems outlined in Water Resource Management:
  1. Water Pollution Level & Potability Prediction (water_potability.csv)
  2. Flood Prediction and Early Warning Alert (flood_prediction.csv)
  3. Smart Irrigation Scheduling (irrigation_data.csv)
=============================================================================
"""

import os
import joblib
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
MODELS_DIR = os.path.join(BASE_DIR, "models")
os.makedirs(MODELS_DIR, exist_ok=True)

def train_water_potability():
    print("\n" + "="*50)
    print(" 1. TRAINING: Water Pollution / Potability Model")
    print("="*50)
    csv_file = os.path.join(DATA_DIR, "water_potability.csv")
    df = pd.read_csv(csv_file)
    
    X = df.drop(columns=["Potability"])
    y = df["Potability"]
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("classifier", RandomForestClassifier(n_estimators=150, max_depth=12, random_state=42))
    ])
    
    pipeline.fit(X_train, y_train)
    acc = accuracy_score(y_test, pipeline.predict(X_test))
    print(f"[✓] Water Potability Model Accuracy: {acc*100:.2f}%")
    
    out_path = os.path.join(MODELS_DIR, "water_potability_model.joblib")
    joblib.dump(pipeline, out_path)
    print(f"[✓] Saved model to: {out_path}")

def train_flood_prediction():
    print("\n" + "="*50)
    print(" 2. TRAINING: Flood Prediction & Alert Model")
    print("="*50)
    csv_file = os.path.join(DATA_DIR, "flood_prediction.csv")
    df = pd.read_csv(csv_file)
    
    # Clean whitespace in column names
    df.columns = df.columns.str.strip()
    
    # Target: 1 for YES, 0 for NO
    df["FLOOD_LABEL"] = (df["FLOODS"].str.strip().str.upper() == "YES").astype(int)
    
    # Feature columns: monthly rainfall and annual rainfall
    month_cols = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC", "ANNUAL RAINFALL"]
    X = df[month_cols]
    y = df["FLOOD_LABEL"]
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="mean")),
        ("scaler", StandardScaler()),
        ("classifier", GradientBoostingClassifier(n_estimators=100, random_state=42))
    ])
    
    pipeline.fit(X_train, y_train)
    acc = accuracy_score(y_test, pipeline.predict(X_test))
    print(f"[✓] Flood Prediction Model Accuracy: {acc*100:.2f}%")
    
    out_path = os.path.join(MODELS_DIR, "flood_prediction_model.joblib")
    joblib.dump(pipeline, out_path)
    print(f"[✓] Saved model to: {out_path}")

def train_irrigation_scheduler():
    print("\n" + "="*50)
    print(" 3. TRAINING: Smart Irrigation Scheduling Model")
    print("="*50)
    csv_file = os.path.join(DATA_DIR, "irrigation_data.csv")
    df = pd.read_csv(csv_file)
    
    X = df[["crop", "moisture", "temp"]]
    y = df["pump"]
    
    preprocessor = ColumnTransformer(transformers=[
        ("num", StandardScaler(), ["moisture", "temp"]),
        ("cat", OneHotEncoder(handle_unknown="ignore"), ["crop"])
    ])
    
    pipeline = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("classifier", RandomForestClassifier(n_estimators=100, random_state=42))
    ])
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    pipeline.fit(X_train, y_train)
    acc = accuracy_score(y_test, pipeline.predict(X_test))
    print(f"[✓] Irrigation Scheduling Model Accuracy: {acc*100:.2f}%")
    
    out_path = os.path.join(MODELS_DIR, "irrigation_model.joblib")
    joblib.dump(pipeline, out_path)
    print(f"[✓] Saved model to: {out_path}")

if __name__ == "__main__":
    train_water_potability()
    train_flood_prediction()
    train_irrigation_scheduler()
    print("\n[SUCCESS] All 3 ML Models Trained and Saved Successfully!")
