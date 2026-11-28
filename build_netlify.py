"""Build static Stlite bundle in netlify_dist/ keeping pure Python Streamlit."""

import os
import shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DIST_DIR = os.path.join(BASE_DIR, "netlify_dist")

INDEX_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no" />
  <title>AquaSense AI | Smart Water Resource Management</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@stlite/browser@1.12.3/build/stlite.css" />
  <style>
    body { margin: 0; background-color: #0b132b; color: #e2e8f0; font-family: system-ui, -apple-system, sans-serif; }
    #boot-banner {
      display: flex; flex-direction: column; align-items: center; justify-content: center;
      height: 100vh; text-align: center; padding: 24px;
    }
    .spinner {
      width: 44px; height: 44px; border: 4px solid rgba(56, 189, 248, 0.2);
      border-top-color: #38bdf8; border-radius: 50%; animation: spin 0.9s linear infinite; margin-bottom: 18px;
    }
    @keyframes spin { to { transform: rotate(360deg); } }
  </style>
</head>
<body>
  <div id="root">
    <div id="boot-banner">
      <div class="spinner"></div>
      <h2 style="margin:0 0 8px 0; color:#38bdf8;">Starting AquaSense AI (Streamlit)...</h2>
      <p style="margin:0; color:#94a3b8; max-width:460px;">
        Loading Python, Scikit-Learn, Pandas, and Plotly in your browser. First load takes ~15–25 seconds.
      </p>
    </div>
  </div>
  <script type="module">
    import { mount } from "https://cdn.jsdelivr.net/npm/@stlite/browser@1.12.3/build/stlite.js";

    mount({
      requirements: ["pandas", "numpy", "scikit-learn", "plotly", "joblib"],
      entrypoint: "app.py",
      files: {
        "app.py": { url: "app.py" },
        ".streamlit/config.toml": { url: ".streamlit/config.toml" },
        "data/water_potability.csv": { url: "data/water_potability.csv" },
        "data/flood_prediction.csv": { url: "data/flood_prediction.csv" },
        "data/irrigation_data.csv": { url: "data/irrigation_data.csv" }
      }
    }, document.getElementById("root"));
  </script>
</body>
</html>
"""


def build():
    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)
    os.makedirs(os.path.join(DIST_DIR, "data"), exist_ok=True)
    os.makedirs(os.path.join(DIST_DIR, ".streamlit"), exist_ok=True)

    with open(os.path.join(DIST_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(INDEX_HTML)

    shutil.copy2(os.path.join(BASE_DIR, "app.py"), os.path.join(DIST_DIR, "app.py"))
    cfg_src = os.path.join(BASE_DIR, ".streamlit", "config.toml")
    if os.path.exists(cfg_src):
        shutil.copy2(cfg_src, os.path.join(DIST_DIR, ".streamlit", "config.toml"))

    for csv_name in ["water_potability.csv", "flood_prediction.csv", "irrigation_data.csv"]:
        shutil.copy2(os.path.join(BASE_DIR, "data", csv_name), os.path.join(DIST_DIR, "data", csv_name))

    print(f"[✓] Built Stlite static bundle in {DIST_DIR}")


if __name__ == "__main__":
    build()
