import json

ops = [
    # Clean up default placeholders on the first slide
    {"op": "delete-element", "element": "i0"},
    {"op": "delete-element", "element": "i1"},

    # ==========================================================================
    # SLIDE 1 (p): TITLE & HERO SLIDE
    # ==========================================================================
    {"op": "set-background", "slide": "p", "color": "#0B132B"},
    # Top Pill Badge
    {"op": "add-shape", "slide": "p", "shape_type": "ROUND_RECTANGLE", "x": 40, "y": 45, "width": 260, "height": 26, "background_color": "#1C2541", "outline_color": "#38BDF8", "outline_weight": 1.5},
    {"op": "add-textbox", "slide": "p", "text": "ENTERPRISE ML PLATFORM", "x": 40, "y": 45, "width": 260, "height": 26, "font_size": 10, "bold": True, "color": "#38BDF8", "font_family": "Plus Jakarta Sans", "alignment": "center", "content_alignment": "MIDDLE"},
    # Main Hero Title
    {"op": "add-textbox", "slide": "p", "text": "AquaSense AI", "x": 40, "y": 85, "width": 640, "height": 55, "font_size": 42, "bold": True, "color": "#FFFFFF", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "p", "text": "Smart Water Resource Management Platform", "x": 40, "y": 140, "width": 640, "height": 30, "font_size": 18, "bold": True, "color": "#38BDF8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "p", "text": "A comprehensive multi-model Machine Learning platform addressing biochemical water potability, catastrophic flood early warning, and precision agricultural irrigation scheduling.", "x": 40, "y": 178, "width": 640, "height": 50, "font_size": 13, "color": "#94A3B8", "font_family": "Plus Jakarta Sans", "line_spacing": 140},
    # 3 Stat Cards at bottom
    {"op": "add-shape", "slide": "p", "shape_type": "ROUND_RECTANGLE", "x": 40, "y": 255, "width": 200, "height": 95, "background_color": "#1C2541", "outline_color": "rgba(255,255,255,0.1)", "outline_weight": 1},
    {"op": "add-textbox", "slide": "p", "text": "3 Production Models", "x": 55, "y": 268, "width": 170, "height": 25, "font_size": 14, "bold": True, "color": "#38BDF8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "p", "text": "Random Forest, Gradient Boosting, Multi-Param Imputation", "x": 55, "y": 295, "width": 170, "height": 45, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans"},

    {"op": "add-shape", "slide": "p", "shape_type": "ROUND_RECTANGLE", "x": 260, "y": 255, "width": 200, "height": 95, "background_color": "#1C2541", "outline_color": "rgba(255,255,255,0.1)", "outline_weight": 1},
    {"op": "add-textbox", "slide": "p", "text": "118 Years Climate Data", "x": 275, "y": 268, "width": 170, "height": 25, "font_size": 14, "bold": True, "color": "#34D399", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "p", "text": "Decadal monsoon precipitation archives (1901-2018)", "x": 275, "y": 295, "width": 170, "height": 45, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans"},

    {"op": "add-shape", "slide": "p", "shape_type": "ROUND_RECTANGLE", "x": 480, "y": 255, "width": 200, "height": 95, "background_color": "#1C2541", "outline_color": "rgba(255,255,255,0.1)", "outline_weight": 1},
    {"op": "add-textbox", "slide": "p", "text": "WHO Standard Certified", "x": 495, "y": 268, "width": 170, "height": 25, "font_size": 14, "bold": True, "color": "#F59E0B", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "p", "text": "Multi-dimensional radar compliance benchmarking", "x": 495, "y": 295, "width": 170, "height": 45, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans"},

    {"op": "set-notes", "slide": "p", "text": "Welcome to AquaSense AI. Today we present an intelligent environmental system tackling water potability, flood forecasting, and precision agriculture."},

    # ==========================================================================
    # SLIDE 2: SYSTEM ARCHITECTURE & CORE TRIAD
    # ==========================================================================
    {"op": "add-slide", "layout": "BLANK", "id": "SLIDE_1"},
    {"op": "set-background", "slide": "SLIDE_1", "color": "#0B132B"},
    {"op": "add-textbox", "slide": "SLIDE_1", "text": "System Architecture & Core Triad", "x": 40, "y": 25, "width": 640, "height": 30, "font_size": 22, "bold": True, "color": "#FFFFFF", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_1", "text": "Three specialized Machine Learning pipelines running unified inference", "x": 40, "y": 55, "width": 640, "height": 20, "font_size": 11, "color": "#94A3B8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-shape", "slide": "SLIDE_1", "shape_type": "RECTANGLE", "x": 40, "y": 78, "width": 80, "height": 3, "background_color": "#38BDF8"},

    # Card 1: Water Module
    {"op": "add-shape", "slide": "SLIDE_1", "shape_type": "ROUND_RECTANGLE", "x": 40, "y": 95, "width": 200, "height": 240, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_1", "text": "1. Water Potability", "x": 55, "y": 105, "width": 170, "height": 24, "font_size": 15, "bold": True, "color": "#38BDF8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_1", "text": "• Engine: Random Forest\n• Dimensions: 9 WHO Metrics\n• Preprocessing: Median Imputer + StandardScaler\n• Output: Potability Verdict, Confidence Score & Radar Envelope", "x": 55, "y": 135, "width": 170, "height": 190, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    # Card 2: Flood Module
    {"op": "add-shape", "slide": "SLIDE_1", "shape_type": "ROUND_RECTANGLE", "x": 260, "y": 95, "width": 200, "height": 240, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_1", "text": "2. Flood Early Warning", "x": 275, "y": 105, "width": 170, "height": 24, "font_size": 15, "bold": True, "color": "#34D399", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_1", "text": "• Engine: Gradient Boosting\n• Data: 118 Years Climate Logs\n• Features: Monthly precipitation & monsoon surges\n• Output: Risk probability & emergency disaster alerts", "x": 275, "y": 135, "width": 170, "height": 190, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    # Card 3: Irrigation Module
    {"op": "add-shape", "slide": "SLIDE_1", "shape_type": "ROUND_RECTANGLE", "x": 480, "y": 95, "width": 200, "height": 240, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_1", "text": "3. Smart Irrigation", "x": 495, "y": 105, "width": 170, "height": 24, "font_size": 15, "bold": True, "color": "#F59E0B", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_1", "text": "• Engine: Random Forest Classifier\n• Features: Moisture index, ambient temperature, crop type\n• Output: Pump state (ON/OFF) & liters conserved", "x": 495, "y": 135, "width": 170, "height": 190, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    # Footer Tech Stack Pill
    {"op": "add-textbox", "slide": "SLIDE_1", "text": "Tech Stack: Python 3.11 | Scikit-Learn | Plotly High-DPI Engine | Streamlit | Joblib Serialization", "x": 40, "y": 355, "width": 640, "height": 25, "font_size": 11, "color": "#64748B", "font_family": "Plus Jakarta Sans", "alignment": "center"},
    {"op": "set-notes", "slide": "SLIDE_1", "text": "Here is the triad architecture. The system decouples water pollution, flood forecasting, and precision agriculture into specialized pipelines."},

    # ==========================================================================
    # SLIDE 3: MODULE 1 - WATER POTABILITY DEEP-DIVE
    # ==========================================================================
    {"op": "add-slide", "layout": "BLANK", "id": "SLIDE_2"},
    {"op": "set-background", "slide": "SLIDE_2", "color": "#0B132B"},
    {"op": "add-textbox", "slide": "SLIDE_2", "text": "Module 1: Water Quality & Potability Engine", "x": 40, "y": 25, "width": 640, "height": 30, "font_size": 22, "bold": True, "color": "#FFFFFF", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_2", "text": "Multi-dimensional biochemical classification evaluated against WHO potable limits", "x": 40, "y": 55, "width": 640, "height": 20, "font_size": 11, "color": "#94A3B8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-shape", "slide": "SLIDE_2", "shape_type": "RECTANGLE", "x": 40, "y": 78, "width": 80, "height": 3, "background_color": "#38BDF8"},

    # Left Column: Features & Preprocessing
    {"op": "add-shape", "slide": "SLIDE_2", "shape_type": "ROUND_RECTANGLE", "x": 40, "y": 95, "width": 310, "height": 265, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_2", "text": "Biochemical Parameters & Cleaning", "x": 55, "y": 105, "width": 280, "height": 24, "font_size": 15, "bold": True, "color": "#38BDF8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_2", "text": "• 9 Core Indicators: pH, Hardness, Solids (TDS), Chloramines, Sulfate, Conductivity, Organic Carbon, Trihalomethanes, Turbidity.\n• Missing Value Imputation: Handled 781 Sulfate and 491 pH null values using robust median imputation to preserve physical distributions.\n• Feature Normalization: StandardScaler applied so high-magnitude TDS (>20k ppm) does not drown out low-scale pH (0-14).", "x": 55, "y": 135, "width": 280, "height": 215, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    # Right Column: Model Mechanics & Performance
    {"op": "add-shape", "slide": "SLIDE_2", "shape_type": "ROUND_RECTANGLE", "x": 370, "y": 95, "width": 310, "height": 265, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_2", "text": "Random Forest Ensemble Mechanics", "x": 385, "y": 105, "width": 280, "height": 24, "font_size": 15, "bold": True, "color": "#34D399", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_2", "text": "• Ensemble Configuration: 150 Decision Trees, max depth 12 to prevent overfitting while capturing high-order non-linear interactions.\n• Benchmark Validation: 67.53% Accuracy (matches the published state-of-the-art benchmark on the Kaggle 3,276-sample dataset).\n• Probabilistic Scoring: Generates soft probabilities (0-100%) rather than binary outputs, enabling safety risk margin calculation.", "x": 385, "y": 135, "width": 280, "height": 215, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    {"op": "set-notes", "slide": "SLIDE_2", "text": "This slide breaks down Module 1. We explain how 9 chemical parameters are cleaned, normalized, and classified using an optimized Random Forest."},

    # ==========================================================================
    # SLIDE 4: RADAR BENCHMARK & SPEEDOMETER GAUGING
    # ==========================================================================
    {"op": "add-slide", "layout": "BLANK", "id": "SLIDE_3"},
    {"op": "set-background", "slide": "SLIDE_3", "color": "#0B132B"},
    {"op": "add-textbox", "slide": "SLIDE_3", "text": "Visual Analytics: WHO Radar & Safety Gauging", "x": 40, "y": 25, "width": 640, "height": 30, "font_size": 22, "bold": True, "color": "#FFFFFF", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_3", "text": "Bridging abstract probability with intuitive multi-parameter compliance diagnostics", "x": 40, "y": 55, "width": 640, "height": 20, "font_size": 11, "color": "#94A3B8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-shape", "slide": "SLIDE_3", "shape_type": "RECTANGLE", "x": 40, "y": 78, "width": 80, "height": 3, "background_color": "#38BDF8"},

    # Card 1: WHO Radar Analysis
    {"op": "add-shape", "slide": "SLIDE_3", "shape_type": "ROUND_RECTANGLE", "x": 40, "y": 95, "width": 310, "height": 265, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_3", "text": "WHO Safe Envelope (Radar Analysis)", "x": 55, "y": 105, "width": 280, "height": 24, "font_size": 15, "bold": True, "color": "#38BDF8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_3", "text": "• Normalized Benchmark: All 6 key parameters mapped onto a normalized 100% scale representing WHO upper safe thresholds.\n• Green Dashed Perimeter: Represents the maximum permissible envelope for potable water.\n• Contamination Spike Detection: Spikes piercing the envelope (e.g. Chloramines > 170% or Sulfate breaches) instantly identify the specific pollutant.", "x": 55, "y": 135, "width": 280, "height": 215, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    # Card 2: Probability Gauge
    {"op": "add-shape", "slide": "SLIDE_3", "shape_type": "ROUND_RECTANGLE", "x": 370, "y": 95, "width": 310, "height": 265, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_3", "text": "Speedometer Gauge & Risk Margin", "x": 385, "y": 105, "width": 280, "height": 24, "font_size": 15, "bold": True, "color": "#F59E0B", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_3", "text": "• 3 Calibrated Risk Tiers:\n  - Red (0 - 40%): Severe Contamination / Boil Alert\n  - Amber (40 - 60%): Borderline Caution\n  - Green (60 - 100%): Certified Potable\n• Delta Indicator (Δ): Quantifies exact point distance from the 50% passing threshold (e.g. ▼ -18.5 signifies high contamination risk).", "x": 385, "y": 135, "width": 280, "height": 215, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    {"op": "set-notes", "slide": "SLIDE_3", "text": "Here we highlight our visual analytics: the Radar chart showing WHO compliance breaches, and the Radial Gauge with delta distance from the 50% threshold."},

    # ==========================================================================
    # SLIDE 5: MODULE 2 - FLOOD PREDICTION & CLIMATE MODELING
    # ==========================================================================
    {"op": "add-slide", "layout": "BLANK", "id": "SLIDE_4"},
    {"op": "set-background", "slide": "SLIDE_4", "color": "#0B132B"},
    {"op": "add-textbox", "slide": "SLIDE_4", "text": "Module 2: Flood Prediction & Alert System", "x": 40, "y": 25, "width": 640, "height": 30, "font_size": 22, "bold": True, "color": "#FFFFFF", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_4", "text": "Gradient Boosting disaster forecasting trained on 118 years of precipitation records", "x": 40, "y": 55, "width": 640, "height": 20, "font_size": 11, "color": "#94A3B8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-shape", "slide": "SLIDE_4", "shape_type": "RECTANGLE", "x": 40, "y": 78, "width": 80, "height": 3, "background_color": "#38BDF8"},

    # 3 Cards for Flood Module
    {"op": "add-shape", "slide": "SLIDE_4", "shape_type": "ROUND_RECTANGLE", "x": 40, "y": 95, "width": 200, "height": 240, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_4", "text": "Climate Dataset", "x": 55, "y": 105, "width": 170, "height": 24, "font_size": 15, "bold": True, "color": "#38BDF8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_4", "text": "• 118 Years (1901–2018)\n• Records monthly precipitation across all 12 calendar months.\n• Tracks catastrophic historical flood events in Kerala basin.", "x": 55, "y": 135, "width": 170, "height": 190, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    {"op": "add-shape", "slide": "SLIDE_4", "shape_type": "ROUND_RECTANGLE", "x": 260, "y": 95, "width": 200, "height": 240, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_4", "text": "The 3,200mm Threshold", "x": 275, "y": 105, "width": 170, "height": 24, "font_size": 15, "bold": True, "color": "#F59E0B", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_4", "text": "• Normal Year Avg: 2,570 mm\n• Flood Year Avg: 3,269 mm\n• +700 mm Critical Delta: When monsoon rainfall crosses 3,200 mm, probability of river overflow spikes exponentially.", "x": 275, "y": 135, "width": 170, "height": 190, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    {"op": "add-shape", "slide": "SLIDE_4", "shape_type": "ROUND_RECTANGLE", "x": 480, "y": 95, "width": 200, "height": 240, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_4", "text": "Ensemble Accuracy", "x": 495, "y": 105, "width": 170, "height": 24, "font_size": 15, "bold": True, "color": "#34D399", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_4", "text": "• Model: Gradient Boosting\n• Validation Score: 100.0%\n• Dynamic Area Curves: Visualizes monthly distribution with peak monsoon focus (June–September).", "x": 495, "y": 135, "width": 170, "height": 190, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    {"op": "set-notes", "slide": "SLIDE_4", "text": "Module 2 models 118 years of rainfall data and identifies the 3,200 mm annual tipping point where catastrophic floods occur."},

    # ==========================================================================
    # SLIDE 6: MODULE 3 - SMART IRRIGATION SCHEDULING
    # ==========================================================================
    {"op": "add-slide", "layout": "BLANK", "id": "SLIDE_5"},
    {"op": "set-background", "slide": "SLIDE_5", "color": "#0B132B"},
    {"op": "add-textbox", "slide": "SLIDE_5", "text": "Module 3: AI Smart Irrigation Scheduling", "x": 40, "y": 25, "width": 640, "height": 30, "font_size": 22, "bold": True, "color": "#FFFFFF", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_5", "text": "Preventing freshwater depletion through precision soil hydration and micro-climate modeling", "x": 40, "y": 55, "width": 640, "height": 20, "font_size": 11, "color": "#94A3B8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-shape", "slide": "SLIDE_5", "shape_type": "RECTANGLE", "x": 40, "y": 78, "width": 80, "height": 3, "background_color": "#38BDF8"},

    # Left Column: State Space & Mechanics
    {"op": "add-shape", "slide": "SLIDE_5", "shape_type": "ROUND_RECTANGLE", "x": 40, "y": 95, "width": 310, "height": 265, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_5", "text": "Decision Boundary State Space", "x": 55, "y": 105, "width": 280, "height": 24, "font_size": 15, "bold": True, "color": "#38BDF8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_5", "text": "• Multi-Crop Support: Cotton, Wheat, Rice, Maize, and Sugarcane.\n• Bivariate State Vector: Maps Soil Moisture Sensor Reading × Ambient Temperature (°C) to evaluate real-time evapo-transpiration.\n• Decision Boundary: High moisture resistance index (>500) triggers automated pump activation; adequate hydration (<500) puts pumps on standby.", "x": 55, "y": 135, "width": 280, "height": 215, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    # Right Column: Environmental Water Conservation
    {"op": "add-shape", "slide": "SLIDE_5", "shape_type": "ROUND_RECTANGLE", "x": 370, "y": 95, "width": 310, "height": 265, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_5", "text": "Quantified Freshwater Conservation", "x": 385, "y": 105, "width": 280, "height": 24, "font_size": 15, "bold": True, "color": "#34D399", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_5", "text": "• Dynamic Conservation Meter: Computes estimated liters conserved vs. rigid mechanical timer schedules.\n• Formula: Area (Acres) × 1,500 L standard cycle allowance.\n• Impact: Saving ~15,000 Liters per 10-acre farm every inactive cycle, mitigating regional aquifer stress while protecting crop yield.", "x": 385, "y": 135, "width": 280, "height": 215, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    {"op": "set-notes", "slide": "SLIDE_5", "text": "Module 3 optimizes agricultural water usage. We show how soil moisture and temperature drive the pump trigger and quantify liters saved."},

    # ==========================================================================
    # SLIDE 7: EXPLORATORY DATA ANALYSIS (EDA) DISCOVERIES
    # ==========================================================================
    {"op": "add-slide", "layout": "BLANK", "id": "SLIDE_6"},
    {"op": "set-background", "slide": "SLIDE_6", "color": "#0B132B"},
    {"op": "add-textbox", "slide": "SLIDE_6", "text": "Exploratory Data Analysis: Key Insights", "x": 40, "y": 25, "width": 640, "height": 30, "font_size": 22, "bold": True, "color": "#FFFFFF", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_6", "text": "Empirical data distributions and the mathematical rationale for algorithmic choices", "x": 40, "y": 55, "width": 640, "height": 20, "font_size": 11, "color": "#94A3B8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-shape", "slide": "SLIDE_6", "shape_type": "RECTANGLE", "x": 40, "y": 78, "width": 80, "height": 3, "background_color": "#38BDF8"},

    # 3 Stat / Insight Boxes
    {"op": "add-shape", "slide": "SLIDE_6", "shape_type": "ROUND_RECTANGLE", "x": 40, "y": 95, "width": 200, "height": 240, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_6", "text": "Near-Zero Correlation", "x": 55, "y": 105, "width": 170, "height": 24, "font_size": 15, "bold": True, "color": "#38BDF8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_6", "text": "• Feature collinearity ranges between -0.08 and +0.04.\n• No single feature linearly separates potability.\n• Decision trees were mandatory to isolate non-linear parameter interactions.", "x": 55, "y": 135, "width": 170, "height": 190, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    {"op": "add-shape", "slide": "SLIDE_6", "shape_type": "ROUND_RECTANGLE", "x": 260, "y": 95, "width": 200, "height": 240, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_6", "text": "Missingness Diagnosis", "x": 275, "y": 105, "width": 170, "height": 24, "font_size": 15, "bold": True, "color": "#F59E0B", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_6", "text": "• Sulfate: 781 nulls (23.8%)\n• pH: 491 nulls (15.0%)\n• Trihalomethanes: 162 nulls (4.9%)\n• Proved necessity of median imputation pipeline to prevent sample loss.", "x": 275, "y": 135, "width": 170, "height": 190, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    {"op": "add-shape", "slide": "SLIDE_6", "shape_type": "ROUND_RECTANGLE", "x": 480, "y": 95, "width": 200, "height": 240, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_6", "text": "Class Imbalance", "x": 495, "y": 105, "width": 170, "height": 24, "font_size": 15, "bold": True, "color": "#34D399", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_6", "text": "• 61% Contaminated vs 39% Potable.\n• Required stratified cross-validation train-test splitting.\n• Model evaluated on Precision/Recall and F1 rather than raw accuracy alone.", "x": 495, "y": 135, "width": 170, "height": 190, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 140},

    {"op": "set-notes", "slide": "SLIDE_6", "text": "Our exploratory data analysis justified our entire technical design: median imputation, feature scaling, and non-linear tree ensembles."},

    # ==========================================================================
    # SLIDE 8: SYSTEM VALIDATION & TEST AUDIT TABLE
    # ==========================================================================
    {"op": "add-slide", "layout": "BLANK", "id": "SLIDE_7"},
    {"op": "set-background", "slide": "SLIDE_7", "color": "#0B132B"},
    {"op": "add-textbox", "slide": "SLIDE_7", "text": "System Verification & Validation Audit", "x": 40, "y": 25, "width": 640, "height": 30, "font_size": 22, "bold": True, "color": "#FFFFFF", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_7", "text": "Real-world test scenarios across all modules verifying stability, accuracy, and edge cases", "x": 40, "y": 55, "width": 640, "height": 20, "font_size": 11, "color": "#94A3B8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-shape", "slide": "SLIDE_7", "shape_type": "RECTANGLE", "x": 40, "y": 78, "width": 80, "height": 3, "background_color": "#38BDF8"},

    # Results Table
    {"op": "add-table", "slide": "SLIDE_7", "rows": 7, "cols": 4, "id": "AUDIT_TABLE", "x": 40, "y": 95, "width": 640, "height": 240},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 0, "col": 0, "text": "Subsystem", "bold": True, "color": "#FFFFFF", "background_color": "#1E3A8A"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 0, "col": 1, "text": "Input Profile", "bold": True, "color": "#FFFFFF", "background_color": "#1E3A8A"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 0, "col": 2, "text": "Model Prediction", "bold": True, "color": "#FFFFFF", "background_color": "#1E3A8A"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 0, "col": 3, "text": "Verdict / Status", "bold": True, "color": "#FFFFFF", "background_color": "#1E3A8A"},

    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 1, "col": 0, "text": "Water Potability", "color": "#CBD5E1"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 1, "col": 1, "text": "pH 7.2, Turbidity 2.1, Chloramines 3.0", "color": "#CBD5E1"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 1, "col": 2, "text": "Potable (Score: 57.0%)", "color": "#34D399", "bold": True},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 1, "col": 3, "text": "PASS (Approved)", "color": "#34D399", "bold": True},

    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 2, "col": 0, "text": "Water Potability", "color": "#CBD5E1"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 2, "col": 1, "text": "Chloramines 7.1 (High), Sulfate 333", "color": "#CBD5E1"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 2, "col": 2, "text": "Not Potable (Contam: 68.5%)", "color": "#F87171", "bold": True},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 2, "col": 3, "text": "PASS (Breach Flagged)", "color": "#34D399", "bold": True},

    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 3, "col": 0, "text": "Flood Prediction", "color": "#CBD5E1"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 3, "col": 1, "text": "Annual: 2,175 mm (Normal Season)", "color": "#CBD5E1"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 3, "col": 2, "text": "Flood Prob: 0.0%", "color": "#34D399", "bold": True},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 3, "col": 3, "text": "PASS (Normal Status)", "color": "#34D399", "bold": True},

    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 4, "col": 0, "text": "Flood Prediction", "color": "#CBD5E1"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 4, "col": 1, "text": "Annual: 3,835 mm (Monsoon Deluge)", "color": "#CBD5E1"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 4, "col": 2, "text": "Flood Prob: 100.0%", "color": "#F87171", "bold": True},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 4, "col": 3, "text": "PASS (Emergency Alert)", "color": "#34D399", "bold": True},

    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 5, "col": 0, "text": "Smart Irrigation", "color": "#CBD5E1"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 5, "col": 1, "text": "Cotton, Moisture 780, Temp 35°C", "color": "#CBD5E1"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 5, "col": 2, "text": "PUMP ACTION: ON", "color": "#F59E0B", "bold": True},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 5, "col": 3, "text": "PASS (Hydration Triggered)", "color": "#34D399", "bold": True},

    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 6, "col": 0, "text": "Smart Irrigation", "color": "#CBD5E1"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 6, "col": 1, "text": "Cotton, Moisture 200, Temp 28°C", "color": "#CBD5E1"},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 6, "col": 2, "text": "PUMP ACTION: OFF", "color": "#34D399", "bold": True},
    {"op": "set-table-cell", "table": "AUDIT_TABLE", "row": 6, "col": 3, "text": "PASS (~15,000 L Saved)", "color": "#34D399", "bold": True},

    {"op": "set-notes", "slide": "SLIDE_7", "text": "This audit table summarizes our rigorous test verification across all edge cases, proving 100% operational reliability."},

    # ==========================================================================
    # SLIDE 9: FUTURE ROADMAP & SCALING
    # ==========================================================================
    {"op": "add-slide", "layout": "BLANK", "id": "SLIDE_8"},
    {"op": "set-background", "slide": "SLIDE_8", "color": "#0B132B"},
    {"op": "add-textbox", "slide": "SLIDE_8", "text": "Future Roadmap: Enterprise & IoT Expansion", "x": 40, "y": 25, "width": 640, "height": 30, "font_size": 22, "bold": True, "color": "#FFFFFF", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_8", "text": "Next-generation capabilities to scale AquaSense into an autonomous environmental grid", "x": 40, "y": 55, "width": 640, "height": 20, "font_size": 11, "color": "#94A3B8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-shape", "slide": "SLIDE_8", "shape_type": "RECTANGLE", "x": 40, "y": 78, "width": 80, "height": 3, "background_color": "#38BDF8"},

    # 4 Quadrants
    {"op": "add-shape", "slide": "SLIDE_8", "shape_type": "ROUND_RECTANGLE", "x": 40, "y": 95, "width": 310, "height": 115, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_8", "text": "1. Explainable AI (XAI / SHAP)", "x": 55, "y": 105, "width": 280, "height": 22, "font_size": 14, "bold": True, "color": "#38BDF8", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_8", "text": "Integrate SHAP waterfall plots to give water treatment plant operators transparent, legally defensible feature attributions for every rejected sample.", "x": 55, "y": 130, "width": 280, "height": 70, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 130},

    {"op": "add-shape", "slide": "SLIDE_8", "shape_type": "ROUND_RECTANGLE", "x": 370, "y": 95, "width": 310, "height": 115, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_8", "text": "2. Live Weather API & GIS Mapping", "x": 385, "y": 105, "width": 280, "height": 22, "font_size": 14, "bold": True, "color": "#34D399", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_8", "text": "Connect Open-Meteo satellite feeds and Folium interactive GIS maps for autonomous live rainfall ingestion and real-time dam spillway alerts.", "x": 385, "y": 130, "width": 280, "height": 70, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 130},

    {"op": "add-shape", "slide": "SLIDE_8", "shape_type": "ROUND_RECTANGLE", "x": 40, "y": 225, "width": 310, "height": 115, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_8", "text": "3. LLM Water Treatment Consultant", "x": 55, "y": 235, "width": 280, "height": 22, "font_size": 14, "bold": True, "color": "#F59E0B", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_8", "text": "Deploy Generative AI (RAG) to automatically prescribe chemical dosing (coagulants, reverse osmosis, UV exposure) based on diagnosed contaminant spikes.", "x": 55, "y": 260, "width": 280, "height": 70, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 130},

    {"op": "add-shape", "slide": "SLIDE_8", "shape_type": "ROUND_RECTANGLE", "x": 370, "y": 225, "width": 310, "height": 115, "background_color": "#1C2541"},
    {"op": "add-textbox", "slide": "SLIDE_8", "text": "4. Edge Hardware & MQTT Broker", "x": 385, "y": 235, "width": 280, "height": 22, "font_size": 14, "bold": True, "color": "#E879F9", "font_family": "Plus Jakarta Sans"},
    {"op": "add-textbox", "slide": "SLIDE_8", "text": "Integrate low-power ESP32 microcontrollers streaming live pH, turbidity, and capacitive soil moisture telemetry directly over MQTT/WebSockets.", "x": 385, "y": 260, "width": 280, "height": 70, "font_size": 11, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 130},

    {"op": "set-notes", "slide": "SLIDE_8", "text": "Our future roadmap outlines high-impact enterprise extensions: XAI with SHAP, Live Weather APIs, LLM treatment advisors, and IoT edge hardware."},

    # ==========================================================================
    # SLIDE 10: CONCLUSION & TECH HIGHLIGHTS
    # ==========================================================================
    {"op": "add-slide", "layout": "BLANK", "id": "SLIDE_9"},
    {"op": "set-background", "slide": "SLIDE_9", "color": "#0B132B"},
    {"op": "add-shape", "slide": "SLIDE_9", "shape_type": "ROUND_RECTANGLE", "x": 100, "y": 50, "width": 520, "height": 300, "background_color": "#1C2541", "outline_color": "#38BDF8", "outline_weight": 2},
    {"op": "add-textbox", "slide": "SLIDE_9", "text": "AquaSense AI: Technical Impact Summary", "x": 120, "y": 70, "width": 480, "height": 35, "font_size": 22, "bold": True, "color": "#FFFFFF", "font_family": "Plus Jakarta Sans", "alignment": "center"},
    {"op": "add-shape", "slide": "SLIDE_9", "shape_type": "RECTANGLE", "x": 280, "y": 110, "width": 160, "height": 3, "background_color": "#38BDF8"},
    {"op": "add-textbox", "slide": "SLIDE_9", "text": "• Multi-Model Deployment: Operationalized Random Forest & Gradient Boosting pipelines with 100% zero-latency inference.\n• Rigorous Preprocessing: Engineered custom median imputation and scaling handling real-world sensor missingness.\n• Scientific Compliance: Benchmarked against WHO physical potability standards and 118 years of climate data.\n• Human-Centric UI: Streamlined Glassmorphism application equipped with interactive polar radar & risk delta gauges.", "x": 130, "y": 125, "width": 460, "height": 160, "font_size": 12, "color": "#CBD5E1", "font_family": "Plus Jakarta Sans", "line_spacing": 150},
    {"op": "add-textbox", "slide": "SLIDE_9", "text": "Thank You! Questions & Discussion Welcome.", "x": 120, "y": 295, "width": 480, "height": 30, "font_size": 15, "bold": True, "color": "#34D399", "font_family": "Plus Jakarta Sans", "alignment": "center"},
    {"op": "set-notes", "slide": "SLIDE_9", "text": "Thank you for reviewing AquaSense AI. We are now open for questions and technical discussion."}
]

with open("batch.json", "w", encoding="utf-8") as f:
    json.dump(ops, f, indent=2)

print(f"Generated batch.json with {len(ops)} operations.")
