"""
=============================================================================
Exploratory Data Analysis (EDA) & Data Visualizations Generator
=============================================================================
Analyzes the water quality, flood, and irrigation datasets, prints summaries,
and saves informative plots to the 'static/plots/' directory.
=============================================================================
"""

import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg') # Headless backend for server/command-line execution
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
PLOTS_DIR = os.path.join(BASE_DIR, "static", "plots")
os.makedirs(PLOTS_DIR, exist_ok=True)

# Set visual style
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams.update({'font.sans-serif': 'DejaVu Sans', 'font.size': 11})

def analyze_water_potability():
    print("\n" + "="*60)
    print(" [1/3] EXPLORATORY DATA ANALYSIS: Water Potability")
    print("="*60)
    csv_path = os.path.join(DATA_DIR, "water_potability.csv")
    df = pd.read_csv(csv_path)
    
    print(f"Total Water Samples: {len(df)}")
    print(f"Features: {list(df.columns)}")
    print("\nMissing values per column:")
    print(df.isnull().sum())
    
    # 1. Target Distribution
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.countplot(data=df, x="Potability", palette=["#e74c3c", "#2ecc71"], ax=ax)
    ax.set_title("Water Potability Class Distribution (0=Unsafe, 1=Safe)", fontsize=13, fontweight='bold')
    ax.set_xticklabels(["Not Potable (Unsafe)", "Potable (Safe)"])
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "water_target_distribution.png"), dpi=200)
    plt.close()
    
    # 2. Correlation Heatmap
    fig, ax = plt.subplots(figsize=(10, 8))
    corr = df.corr()
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", cbar=True, ax=ax, linewidths=0.5)
    ax.set_title("Water Quality Features Correlation Matrix", fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "water_correlation_heatmap.png"), dpi=200)
    plt.close()
    
    # 3. Key Feature Distributions (pH, Turbidity, Chloramines)
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    sns.histplot(df["ph"].dropna(), kde=True, color="#3498db", ax=axes[0])
    axes[0].axvline(6.5, color="red", linestyle="--", label="WHO Min (6.5)")
    axes[0].axvline(8.5, color="green", linestyle="--", label="WHO Max (8.5)")
    axes[0].set_title("pH Distribution")
    axes[0].legend()
    
    sns.histplot(df["Turbidity"].dropna(), kde=True, color="#f39c12", ax=axes[1])
    axes[1].axvline(5.0, color="red", linestyle="--", label="WHO Safe Limit (5.0)")
    axes[1].set_title("Turbidity (NTU) Distribution")
    axes[1].legend()

    sns.histplot(df["Solids"].dropna(), kde=True, color="#9b59b6", ax=axes[2])
    axes[2].set_title("Total Dissolved Solids (TDS) Distribution")
    
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "water_key_features.png"), dpi=200)
    plt.close()
    print("[✓] Water potability plots saved successfully!")

def analyze_flood_data():
    print("\n" + "="*60)
    print(" [2/3] EXPLORATORY DATA ANALYSIS: Flood Prediction")
    print("="*60)
    csv_path = os.path.join(DATA_DIR, "flood_prediction.csv")
    df = pd.read_csv(csv_path)
    df.columns = df.columns.str.strip()
    
    # Annual Rainfall trend over time
    fig, ax = plt.subplots(figsize=(12, 5))
    sns.lineplot(data=df, x="YEAR", y="ANNUAL RAINFALL", color="#2980b9", ax=ax, marker='o', markersize=4)
    # Highlight flood years
    flood_years = df[df["FLOODS"].str.strip().str.upper() == "YES"]
    ax.scatter(flood_years["YEAR"], flood_years["ANNUAL RAINFALL"], color="red", s=60, zorder=5, label="Flood Event Recorded")
    ax.set_title("Historical Annual Rainfall & Flood Events (Kerala)", fontsize=13, fontweight='bold')
    ax.set_ylabel("Annual Precipitation (mm)")
    ax.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "flood_historical_trend.png"), dpi=200)
    plt.close()
    print("[✓] Flood trend plots saved successfully!")

def analyze_irrigation_data():
    print("\n" + "="*60)
    print(" [3/3] EXPLORATORY DATA ANALYSIS: Smart Irrigation")
    print("="*60)
    csv_path = os.path.join(DATA_DIR, "irrigation_data.csv")
    df = pd.read_csv(csv_path)
    
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.scatterplot(data=df, x="moisture", y="temp", hue="pump", style="pump", palette=["#27ae60", "#e67e22"], s=70, ax=ax)
    ax.set_title("Soil Moisture vs Temperature Pump Decision Boundary", fontsize=13, fontweight='bold')
    ax.set_xlabel("Soil Moisture Sensor Value (Lower = Dryer)")
    ax.set_ylabel("Ambient Temperature (°C)")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "irrigation_decision_boundary.png"), dpi=200)
    plt.close()
    print("[✓] Irrigation decision boundary plots saved successfully!")

if __name__ == "__main__":
    analyze_water_potability()
    analyze_flood_data()
    analyze_irrigation_data()
    print("\n[COMPLETE] All exploratory data analysis plots generated in static/plots/")
