import os
import joblib
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Set Page Configuration
st.set_page_config(
    page_title="AquaSense AI | Smart Water Resource Management",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.join(BASE_DIR, "models")
DATA_DIR = os.path.join(BASE_DIR, "data")

# ==============================================================================
# PREMIUM GLASSMORPHISM & SMOOTH UI THEME (CSS)
# ==============================================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    /* Hide Streamlit Main Menu (Rerun, Cache, Screen Record, etc.), Deploy Button, and Header */
    #MainMenu, 
    header, 
    footer, 
    .stDeployButton, 
    [data-testid="stHeader"], 
    [data-testid="stToolbar"], 
    [data-testid="stDecoration"], 
    [data-testid="stStatusWidget"],
    #manage-app-button {
        visibility: hidden !important;
        display: none !important;
        height: 0px !important;
    }
    
    /* Top Header Gradient */
    .hero-container {
        background: linear-gradient(135deg, rgba(15, 23, 42, 0.9) 0%, rgba(30, 58, 138, 0.85) 50%, rgba(14, 116, 144, 0.85) 100%);
        border: 1px solid rgba(255, 255, 255, 0.12);
        padding: 30px;
        border-radius: 20px;
        box-shadow: 0 20px 40px -15px rgba(0, 0, 0, 0.4);
        margin-bottom: 25px;
        backdrop-filter: blur(12px);
    }
    .hero-title {
        font-size: 2.4rem !important;
        font-weight: 800;
        background: linear-gradient(90deg, #38BDF8 0%, #818CF8 50%, #34D399 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 8px;
    }
    .hero-subtitle {
        color: #94A3B8;
        font-size: 1.05rem;
        font-weight: 400;
        line-height: 1.5;
    }
    
    /* Sleek Cards */
    .glass-card {
        background: rgba(30, 41, 59, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 22px;
        backdrop-filter: blur(10px);
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.25);
        margin-bottom: 20px;
    }
    
    /* Prediction Banner Cards */
    .result-banner-safe {
        background: linear-gradient(135deg, rgba(6, 78, 59, 0.85) 0%, rgba(4, 120, 87, 0.85) 100%);
        border: 1px solid rgba(52, 211, 153, 0.3);
        border-radius: 16px;
        padding: 24px;
        color: white;
        box-shadow: 0 10px 25px -5px rgba(16, 185, 129, 0.3);
    }
    .result-banner-danger {
        background: linear-gradient(135deg, rgba(127, 29, 29, 0.85) 0%, rgba(185, 28, 28, 0.85) 100%);
        border: 1px solid rgba(248, 113, 113, 0.3);
        border-radius: 16px;
        padding: 24px;
        color: white;
        box-shadow: 0 10px 25px -5px rgba(239, 68, 68, 0.3);
    }
    
    /* Status Badge */
    .badge-pill {
        display: inline-block;
        padding: 6px 14px;
        font-size: 0.82rem;
        font-weight: 700;
        border-radius: 50px;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .badge-safe {
        background-color: rgba(16, 185, 129, 0.2);
        color: #34D399;
        border: 1px solid rgba(16, 185, 129, 0.4);
    }
    .badge-danger {
        background-color: rgba(239, 68, 68, 0.2);
        color: #F87171;
        border: 1px solid rgba(239, 68, 68, 0.4);
    }
    
    /* Streamlit Buttons Enhancement */
    div.stButton > button:first-child {
        background: linear-gradient(90deg, #0EA5E9 0%, #2563EB 100%);
        color: white;
        font-weight: 600;
        font-size: 1rem;
        border: none;
        border-radius: 12px;
        padding: 12px 24px;
        box-shadow: 0 10px 20px -5px rgba(14, 165, 233, 0.4);
        transition: all 0.25s ease-in-out;
    }
    div.stButton > button:first-child:hover {
        transform: translateY(-2px);
        box-shadow: 0 14px 25px -5px rgba(37, 99, 235, 0.55);
        color: white;
    }
    
    /* Clean tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: rgba(30, 41, 59, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 10px;
        padding: 10px 20px;
        color: #94A3B8;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, rgba(14, 165, 233, 0.25) 0%, rgba(37, 99, 235, 0.25) 100%) !important;
        border-color: #38BDF8 !important;
        color: #38BDF8 !important;
    }
</style>
""", unsafe_allow_html=True)

def _train_model_in_memory(kind):
    """Train a pipeline directly from data/*.csv if pre-saved .joblib cannot load."""
    from sklearn.compose import ColumnTransformer
    from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
    from sklearn.impute import SimpleImputer
    from sklearn.model_selection import train_test_split
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import OneHotEncoder, StandardScaler

    if kind == "water":
        df = pd.read_csv(os.path.join(DATA_DIR, "water_potability.csv"))
        X, y = df.drop(columns=["Potability"]), df["Potability"]
        X_train, _, y_train, _ = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
        pipe = Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("classifier", RandomForestClassifier(n_estimators=150, max_depth=12, random_state=42)),
        ])
        return pipe.fit(X_train, y_train)

    if kind == "flood":
        df = pd.read_csv(os.path.join(DATA_DIR, "flood_prediction.csv"))
        df.columns = df.columns.str.strip()
        y = (df["FLOODS"].str.strip().str.upper() == "YES").astype(int)
        cols = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC", "ANNUAL RAINFALL"]
        X_train, _, y_train, _ = train_test_split(df[cols], y, test_size=0.2, random_state=42, stratify=y)
        pipe = Pipeline([
            ("imputer", SimpleImputer(strategy="mean")),
            ("scaler", StandardScaler()),
            ("classifier", GradientBoostingClassifier(n_estimators=100, random_state=42)),
        ])
        return pipe.fit(X_train, y_train)

    df = pd.read_csv(os.path.join(DATA_DIR, "irrigation_data.csv"))
    X, y = df[["crop", "moisture", "temp"]], df["pump"]
    X_train, _, y_train, _ = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    pre = ColumnTransformer([
        ("num", StandardScaler(), ["moisture", "temp"]),
        ("cat", OneHotEncoder(handle_unknown="ignore"), ["crop"]),
    ])
    pipe = Pipeline([
        ("preprocessor", pre),
        ("classifier", RandomForestClassifier(n_estimators=100, random_state=42)),
    ])
    return pipe.fit(X_train, y_train)


# Cache Models
@st.cache_resource
def load_models():
    models = {}
    specs = {
        "water": "water_potability_model.joblib",
        "flood": "flood_prediction_model.joblib",
        "irrigation": "irrigation_model.joblib",
    }
    for key, filename in specs.items():
        path = os.path.join(MODELS_DIR, filename)
        if os.path.exists(path):
            try:
                models[key] = joblib.load(path)
                continue
            except Exception:
                pass
        models[key] = _train_model_in_memory(key)
    return models

# Cache Irrigation Dataset for Decision Space Visualization
@st.cache_data
def load_datasets():
    datasets = {}
    i_path = os.path.join(DATA_DIR, "irrigation_data.csv")
    if os.path.exists(i_path):
        datasets["irrigation"] = pd.read_csv(i_path)
    return datasets

models = load_models()
datasets = load_datasets()

# ==============================================================================
# SIDEBAR NAVIGATION (Minimal & Modern)
# ==============================================================================
st.sidebar.markdown("""
<div style="padding: 10px 0 20px 0;">
    <h2 style="margin: 0; font-weight: 800; background: linear-gradient(90deg, #38BDF8, #818CF8); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">AquaSense AI</h2>
    <p style="margin: 4px 0 0 0; color: #94A3B8; font-size: 0.85rem;">Smart Water Resource Intelligence</p>
</div>
""", unsafe_allow_html=True)

app_section = st.sidebar.radio(
    "NAVIGATION",
    [
        "💧 Water Pollution & Potability",
        "🌊 Flood Risk Early Warning",
        "🌱 Smart Irrigation Advisor"
    ]
)


# Helper function for Plotly Dark Theme Consistency
def apply_plotly_theme(fig, height=350):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(15, 23, 42, 0.4)",
        plot_bgcolor="rgba(15, 23, 42, 0.4)",
        font=dict(family="Plus Jakarta Sans", color="#CBD5E1"),
        height=height,
        margin=dict(l=55, r=55, t=45, b=35),
        hoverlabel=dict(bgcolor="#1E293B", font_size=12, font_family="Plus Jakarta Sans")
    )
    return fig

# ==============================================================================
# MODULE 1: WATER POLLUTION LEVEL & POTABILITY PREDICTION
# ==============================================================================
if app_section == "💧 Water Pollution & Potability":
    st.markdown("""
    <div class="hero-container">
        <div class="hero-title">Water Pollution Level & Potability Prediction</div>
        <div class="hero-subtitle">
            AI-driven biochemical evaluation analyzing sample potability against World Health Organization (WHO) water safety standards.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    water_container = st.container()
    with water_container:
        st.markdown("#### 🔬 Input Water Sample Chemical Parameters")
        
        c1, c2, c3 = st.columns(3)
        with c1:
            ph = st.slider("pH Value", 0.0, 14.0, 7.3, 0.1, help="WHO Permissible Range: 6.5 - 8.5")
            hardness = st.number_input("Hardness (mg/L)", 50.0, 450.0, 196.3, 5.0)
            solids = st.number_input("Total Dissolved Solids - TDS (ppm)", 500.0, 60000.0, 21000.0, 500.0)

        with c2:
            chloramines = st.slider("Chloramines (ppm)", 0.0, 15.0, 7.1, 0.1, help="Disinfectant standard: usually safe < 4 ppm.")
            sulfate = st.number_input("Sulfate (mg/L)", 100.0, 500.0, 333.7, 5.0)
            conductivity = st.number_input("Electrical Conductivity (μS/cm)", 100.0, 800.0, 426.0, 10.0)

        with c3:
            organic_carbon = st.number_input("Organic Carbon (ppm)", 1.0, 35.0, 14.2, 0.5)
            trihalomethanes = st.number_input("Trihalomethanes (μg/L)", 5.0, 150.0, 66.3, 2.0)
            turbidity = st.slider("Turbidity (NTU)", 0.0, 10.0, 3.8, 0.1, help="WHO Standard: < 5 NTU for clean drinking water.")

        st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
        if st.button("⚡ Evaluate Sample Quality", type="primary", use_container_width=True):
            if "water" not in models:
                st.error("Model file not loaded.")
            else:
                input_df = pd.DataFrame([{
                    "ph": ph, "Hardness": hardness, "Solids": solids,
                    "Chloramines": chloramines, "Sulfate": sulfate,
                    "Conductivity": conductivity, "Organic_carbon": organic_carbon,
                    "Trihalomethanes": trihalomethanes, "Turbidity": turbidity
                }])
                
                prediction = models["water"].predict(input_df)[0]
                probabilities = models["water"].predict_proba(input_df)[0]
                safe_pct = probabilities[1] * 100
                unsafe_pct = probabilities[0] * 100
                confidence = safe_pct if prediction == 1 else unsafe_pct

                st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
                
                # Result Presentation Banner
                if prediction == 1:
                    st.markdown(f"""
                    <div class="result-banner-safe">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <div>
                                <span class="badge-pill badge-safe">POTABLE · APPROVED</span>
                                <h2 style="margin: 8px 0 4px 0; color: #ECFDF5; font-weight: 700;">Safe for Human Consumption</h2>
                                <p style="margin: 0; color: #A7F3D0; font-size: 0.95rem;">
                                    Sample falls within acceptable biochemical limits. Model Confidence: <b>{confidence:.1f}%</b>
                                </p>
                            </div>
                            <div style="text-align: right;">
                                <span style="font-size: 2.8rem; font-weight: 800; color: #34D399;">{safe_pct:.0f}%</span><br>
                                <span style="font-size: 0.8rem; color: #A7F3D0; text-transform: uppercase;">Safety Index</span>
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="result-banner-danger">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <div>
                                <span class="badge-pill badge-danger">NON-POTABLE · CONTAMINATED</span>
                                <h2 style="margin: 8px 0 4px 0; color: #FEF2F2; font-weight: 700;">Unsafe for Direct Drinking</h2>
                                <p style="margin: 0; color: #FECACA; font-size: 0.95rem;">
                                    Health advisory alert. Coagulation, filtration, or disinfection required. Model Confidence: <b>{confidence:.1f}%</b>
                                </p>
                            </div>
                            <div style="text-align: right;">
                                <span style="font-size: 2.8rem; font-weight: 800; color: #F87171;">{unsafe_pct:.0f}%</span><br>
                                <span style="font-size: 0.8rem; color: #FECACA; text-transform: uppercase;">Contamination Index</span>
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                st.markdown("<div style='height: 25px;'></div>", unsafe_allow_html=True)
                
                # High-Grade Visualizations Row
                ch1, ch2 = st.columns([1, 1])
                
                with ch1:
                    st.markdown("##### 🧭 WHO Benchmark Compliance (Radar Analysis)")
                    # Radar Chart comparing current sample vs. WHO limits normalized to 100%
                    categories = ['pH', 'Hardness', 'Chloramines', 'Sulfate', 'Conductivity', 'Turbidity']
                    
                    # Normalization against approximate WHO benchmarks
                    sample_vals = [
                        (ph / 8.5) * 100,
                        (hardness / 300.0) * 100,
                        (chloramines / 4.0) * 100,
                        (sulfate / 250.0) * 100,
                        (conductivity / 400.0) * 100,
                        (turbidity / 5.0) * 100
                    ]
                    who_standard = [100, 100, 100, 100, 100, 100]

                    fig_radar = go.Figure()
                    fig_radar.add_trace(go.Scatterpolar(
                        r=who_standard,
                        theta=categories,
                        fill='toself',
                        fillcolor='rgba(52, 211, 153, 0.15)',
                        line=dict(color='#10B981', dash='dash', width=2),
                        name='WHO Safe Envelope'
                    ))
                    fig_radar.add_trace(go.Scatterpolar(
                        r=sample_vals,
                        theta=categories,
                        fill='toself',
                        fillcolor='rgba(14, 165, 233, 0.35)' if prediction == 1 else 'rgba(239, 68, 68, 0.35)',
                        line=dict(color='#38BDF8' if prediction == 1 else '#EF4444', width=3),
                        name='Current Sample'
                    ))
                    fig_radar.update_layout(
                        polar=dict(
                            radialaxis=dict(visible=True, range=[0, 180], showticklabels=False),
                            bgcolor="rgba(15, 23, 42, 0.3)"
                        ),
                        showlegend=True,
                        legend=dict(orientation="h", yanchor="bottom", y=-0.25, xanchor="center", x=0.5)
                    )
                    fig_radar = apply_plotly_theme(fig_radar, height=370)
                    fig_radar.update_layout(margin=dict(l=65, r=65, t=35, b=50))
                    st.plotly_chart(fig_radar, use_container_width=True)

                with ch2:
                    st.markdown("##### 📊 Safety Probability Gauge & Risk Margin")
                    fig_gauge = go.Figure(go.Indicator(
                        mode="gauge+number+delta",
                        value=safe_pct,
                        domain={'x': [0, 1], 'y': [0, 1]},
                        title={'text': "Potability Likelihood Score", 'font': {'size': 16, 'color': '#CBD5E1'}},
                        delta={'reference': 50, 'increasing': {'color': "#10B981"}, 'decreasing': {'color': "#EF4444"}},
                        gauge={
                            'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "#64748B"},
                            'bar': {'color': "#10B981" if prediction == 1 else "#EF4444", 'thickness': 0.3},
                            'bgcolor': "rgba(15, 23, 42, 0.6)",
                            'borderwidth': 1,
                            'bordercolor': "rgba(255,255,255,0.1)",
                            'steps': [
                                {'range': [0, 40], 'color': 'rgba(239, 68, 68, 0.25)'},
                                {'range': [40, 60], 'color': 'rgba(245, 158, 11, 0.25)'},
                                {'range': [60, 100], 'color': 'rgba(16, 185, 129, 0.25)'}
                            ],
                            'threshold': {
                                'line': {'color': "white", 'width': 3},
                                'thickness': 0.8,
                                'value': 50
                            }
                        }
                    ))
                    st.plotly_chart(apply_plotly_theme(fig_gauge, height=360), use_container_width=True)



# ==============================================================================
# MODULE 2: FLOOD RISK EARLY WARNING
# ==============================================================================
elif app_section == "🌊 Flood Risk Early Warning":
    st.markdown("""
    <div class="hero-container">
        <div class="hero-title">Flood Risk Prediction & Early Alert System</div>
        <div class="hero-subtitle">
            Gradient Boosting ensemble model trained on 118 years of meteorological precipitation records to forecast severe inundation risks.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("##### 🌧️ Monsoon Peak Precipitation (mm)")
        jun = st.slider("June (JUN)", 50.0, 1200.0, 560.0, 10.0)
        jul = st.slider("July (JUL)", 100.0, 1500.0, 850.0, 10.0)
        aug = st.slider("August (AUG)", 50.0, 1000.0, 500.0, 10.0)
        sep = st.slider("September (SEP)", 20.0, 800.0, 320.0, 10.0)

    with col2:
        st.markdown("##### 🌦️ Shoulder Season & Cumulative Totals")
        pre_monsoon = st.slider("Pre-Monsoon (Jan–May Total)", 50.0, 800.0, 260.0, 10.0)
        post_monsoon = st.slider("Post-Monsoon (Oct–Dec Total)", 50.0, 800.0, 310.0, 10.0)
        annual_total = pre_monsoon + jun + jul + aug + sep + post_monsoon
        
        st.markdown(f"""
        <div class="glass-card" style="margin-top: 15px;">
            <div style="font-size: 0.85rem; color: #94A3B8; text-transform: uppercase;">Forecasted Annual Precipitation</div>
            <div style="font-size: 2.2rem; font-weight: 800; color: #38BDF8; margin-top: 5px;">{annual_total:,.1f} mm</div>
            <div style="font-size: 0.85rem; color: #64748B; margin-top: 4px;">Baseline Flood Warning Threshold: ~3,200 mm</div>
        </div>
        """, unsafe_allow_html=True)

    if st.button("🚨 Compute Flood Risk Assessment", type="primary", use_container_width=True):
        input_data = pd.DataFrame([{
            "JAN": pre_monsoon * 0.1, "FEB": pre_monsoon * 0.1, "MAR": pre_monsoon * 0.2,
            "APR": pre_monsoon * 0.3, "MAY": pre_monsoon * 0.3, "JUN": jun, "JUL": jul,
            "AUG": aug, "SEP": sep, "OCT": post_monsoon * 0.5, "NOV": post_monsoon * 0.3,
            "DEC": post_monsoon * 0.2, "ANNUAL RAINFALL": annual_total
        }])
        
        pred = models["flood"].predict(input_data)[0]
        prob = models["flood"].predict_proba(input_data)[0][1] * 100
        
        st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
        
        if pred == 1 or prob >= 50.0:
            st.markdown(f"""
            <div class="result-banner-danger">
                <span class="badge-pill badge-danger">CRITICAL FLOOD DISASTER WARNING</span>
                <h2 style="margin: 8px 0 6px 0; color: #FEF2F2; font-weight: 700;">Severe Inundation Warning Triggered</h2>
                <p style="margin: 0; color: #FECACA; font-size: 0.95rem;">
                    Calculated Flood Probability: <b>{prob:.1f}%</b>. High likelihood of reservoir overflow and riverbank breach. Activate emergency drainage gates.
                </p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="result-banner-safe">
                <span class="badge-pill badge-safe">SAFE · NORMAL WATER LOG</span>
                <h2 style="margin: 8px 0 6px 0; color: #ECFDF5; font-weight: 700;">Normal Hydrological Inflow</h2>
                <p style="margin: 0; color: #A7F3D0; font-size: 0.95rem;">
                    Calculated Flood Probability: <b>{prob:.1f}%</b>. Precipitation is within safe drainage absorption tolerances.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
        st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)
        
        # High-Grade Monthly Precipitation Breakdown Area Chart
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        rain_values = [
            pre_monsoon * 0.1, pre_monsoon * 0.1, pre_monsoon * 0.2, pre_monsoon * 0.3, pre_monsoon * 0.3,
            jun, jul, aug, sep, post_monsoon * 0.5, post_monsoon * 0.3, post_monsoon * 0.2
        ]
        
        fig_rain = go.Figure()
        fig_rain.add_trace(go.Bar(
            x=months,
            y=rain_values,
            name="Monthly Rainfall (mm)",
            marker=dict(
                color=rain_values,
                colorscale="Blues",
                line=dict(color="#38BDF8", width=1.5)
            )
        ))
        fig_rain.add_trace(go.Scatter(
            x=months,
            y=rain_values,
            mode='lines+markers',
            name="Precipitation Curve",
            line=dict(color='#F59E0B', width=3)
        ))
        fig_rain.update_layout(
            title="Monthly Rainfall Profile & Monsoon Intensity",
            xaxis_title="Month",
            yaxis_title="Precipitation (mm)"
        )
        st.plotly_chart(apply_plotly_theme(fig_rain, height=360), use_container_width=True)

# ==============================================================================
# MODULE 3: SMART IRRIGATION SCHEDULING
# ==============================================================================
elif app_section == "🌱 Smart Irrigation Advisor":
    st.markdown("""
    <div class="hero-container">
        <div class="hero-title">AI Smart Irrigation & Water Conservation</div>
        <div class="hero-subtitle">
            Precision agriculture intelligence combining real-time soil hydration with ambient temperature to prevent water wastage.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown("##### 🌾 Crop & Soil Hydration Metrics")
        crop = st.selectbox("Cultivated Crop Variety", ["cotton", "wheat", "rice", "maize", "sugarcane"])
        moisture = st.slider("Soil Moisture Sensor Index", 100, 1000, 420, 10, help="Lower index indicates parched/dry soil.")
    with col2:
        st.markdown("##### 🌡️ Climate & Farm Topology")
        temp = st.slider("Ambient Temperature (°C)", 10, 50, 32, 1)
        farm_area = st.number_input("Cultivation Area (Acres)", 1.0, 500.0, 10.0, 1.0)

    if st.button("⚡ Evaluate Irrigation Decision", type="primary", use_container_width=True):
        input_data = pd.DataFrame([{"crop": crop, "moisture": moisture, "temp": temp}])
        pump_state = models["irrigation"].predict(input_data)[0]
        
        st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
        
        if pump_state == 1:
            st.markdown(f"""
            <div class="result-banner-danger" style="background: linear-gradient(135deg, rgba(146, 64, 14, 0.9) 0%, rgba(217, 119, 6, 0.9) 100%); border-color: #FCD34D;">
                <span class="badge-pill" style="background: rgba(254, 240, 138, 0.2); color: #FEF08A; border: 1px solid #FEF08A;">PUMP ACTION · ACTIVATE</span>
                <h2 style="margin: 8px 0 6px 0; color: #FFFBEB; font-weight: 700;">Irrigation Pump ON</h2>
                <p style="margin: 0; color: #FEF3C7; font-size: 0.95rem;">
                    Soil moisture ({moisture}) has dipped below critical saturation threshold for <b>{crop}</b> in {temp}°C climate. Automated valves triggered.
                </p>
            </div>
            """, unsafe_allow_html=True)
        else:
            saved_liters = farm_area * 1500
            st.markdown(f"""
            <div class="result-banner-safe">
                <span class="badge-pill badge-safe">PUMP ACTION · STANDBY</span>
                <h2 style="margin: 8px 0 6px 0; color: #ECFDF5; font-weight: 700;">Irrigation Pump OFF (Hydration Sufficient)</h2>
                <p style="margin: 0; color: #A7F3D0; font-size: 0.95rem;">
                    Root zone retains optimal water reserves. Conserving freshwater aquifers.<br>
                    <b>Estimated Conservation:</b> ~{saved_liters:,.0f} Liters of freshwater saved in this cycle.
                </p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)
        
        # High Grade Interactive Decision Boundary Scatter
        if "irrigation" in datasets:
            irr_df = datasets["irrigation"]
            fig_boundary = px.scatter(
                irr_df, 
                x="moisture", 
                y="temp", 
                color="pump",
                symbol="pump",
                labels={"moisture": "Soil Moisture Sensor Index", "temp": "Ambient Temperature (°C)", "pump": "Pump State"},
                title="AI Decision Boundary: Moisture vs. Temperature State Space",
                color_discrete_map={0: "#10B981", 1: "#EF4444"}
            )
            # Add user current point
            fig_boundary.add_trace(go.Scatter(
                x=[moisture], 
                y=[temp], 
                mode='markers+text',
                marker=dict(size=18, color="#F59E0B", symbol="star", line=dict(color="white", width=2)),
                name="Your Farm Sensor",
                text=["Your Reading"],
                textposition="top center"
            ))
            st.plotly_chart(apply_plotly_theme(fig_boundary, height=380), use_container_width=True)

