# 💧 AquaSense AI: Smart Water Resource Management Platform

An end-to-end Machine Learning and AI platform designed to address critical environmental challenges in water resources:
1. **Water Pollution Level & Potability Prediction:** Evaluates water chemistry metrics against WHO safety guidelines to classify potability.
2. **Flood Prediction & Early Warning Alert:** Detects anomalous seasonal monsoon precipitation to forecast catastrophic flood risks.
3. **Smart Irrigation Scheduling:** Analyzes soil moisture and ambient temperature to optimize agricultural pump activation and conserve water.

---

## 🏗️ Project Architecture & Directory Layout

```
H:\Project\
│── data\
│   ├── water_potability.csv         # 3,276 water samples across 9 chemical/physical indicators
│   ├── flood_prediction.csv         # Historical monthly rainfall & flood records (1901-2018)
│   └── irrigation_data.csv          # Multi-crop soil moisture & pump decision logs
│── models\
│   ├── water_potability_model.joblib# Trained Random Forest classifier for water safety
│   ├── flood_prediction_model.joblib# Trained Gradient Boosting model for flood risks
│   └── irrigation_model.joblib      # Trained Random Forest model for smart irrigation
│── venv\                            # Isolated Python 3.11 virtual environment
│── train_water_potability.py        # Dedicated water potability training pipeline
│── train_all_models.py              # Unified trainer for all 3 machine learning models
│── app.py                           # Full-featured Streamlit interactive web dashboard
│── run_app.bat                      # 1-Click launcher for the web application
│── train_models.bat                 # 1-Click launcher to re-train all models
│── requirements.txt                 # Project dependencies
└── README.md                        # Documentation
```

---

## ⚡ How to Run the Project

### Option A: The 1-Click Launchers (Easiest)
* **To launch the Web Application:** Simply double-click `run_app.bat`.
* **To re-train the models:** Simply double-click `train_models.bat`.

### Option B: Terminal Command Line
Open your terminal in `H:\Project`:
```powershell
.\venv\Scripts\Activate.ps1
streamlit run app.py
```
The interactive application will automatically open in your default browser at `http://localhost:8501`.

---

## 🧪 Features Included in the Web Application (`app.py`)
- **Single Sample Lab Analyzer:** Interactive sliders for laboratory measurements (pH, Turbidity, TDS, Chloramines) with WHO safe threshold indicators, radar compliance spider charts, and radial probability gauges.
- **Flood Forecast Severity Meter:** Early warning alerts for monsoon and annual precipitation spikes with precipitation breakdown bar/area charts.
- **Water Conservation Calculator:** Estimates gallons/liters of freshwater saved by automated irrigation with interactive decision boundary state space visualization.
