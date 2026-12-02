# Breast Cancer Wisconsin — Exploratory Analysis, PCA & Clinical Decision Support
**Author:** Ahmed Channoufi

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://breast-cancer-ml-ipwptpxydd62rzmv2t7fy8.streamlit.app/)

**Live Web App:** https://breast-cancer-ml-ipwptpxydd62rzmv2t7fy8.streamlit.app/

End-to-end Data Science & Machine Learning project built on the *Breast Cancer Wisconsin (Original)* dataset: Linux shell acquisition and data cleaning, Principal Component Analysis (manual NumPy vs. Scikit-learn), supervised classification benchmarking, and a multilingual (**English / Français / العربية**) Streamlit clinical decision-support application.

## Project Structure

- `Data/`: Raw downloaded dataset and intermediate shell cleaning stages
- `Results/`: Final cleaned dataset ready for analysis and modeling
  - `breast_cancer_clean.csv` — 691 observations × 11 columns, 0 missing values (453 benign, 238 malignant)
- `work/`: Sequential Jupyter notebooks covering the full pipeline
  1. `01_Dataset_Download_and_Exploration.ipynb` — Dataset download and initial inspection using Linux CLI tools (Bash)
  2. `02_Data_Quality_Analysis.ipynb` — Missing value (`?`) audit, column validation, and class distribution (Bash)
  3. `03_Data_Cleaning.ipynb` — Deduplication, invalid row filtering, median imputation, and final export (Bash)
  4. `04_PCA_Manual_vs_Sklearn.ipynb` — Principal Component Analysis from scratch (NumPy) vs. Scikit-learn (`PCA`)
  5. `05_Classification_ML.ipynb` — Model benchmarking (Logistic Regression, KNN, SVM, Decision Tree, Random Forest), 5-fold cross-validation, and model export to `models/`
- `models/`: Deployed inference artifacts
  - `scaler.joblib` — `StandardScaler` fitted on the training split
  - `logistic_regression.joblib` — `LogisticRegression` (97.12% test accuracy, 97.92% malignant recall)
  - `model_info.json` — Validation metrics, reference cohort means, and SHA-256 checksums
- `app/`: Multilingual Streamlit clinical decision-support web app (Human-in-the-Loop safety notice, SHA-256 verification, 1-page A4 PDF export)
  - `streamlit_app.py` — Clinician UI (9 cytological criteria 1–10, malignancy gauge, key contributing factors, PDF export)
  - `model_engine.py` — SHA-256 artifact verification, real-time inference, and RTL/LTR PDF report builder
  - `i18n.py` — Complete English / Français / العربية translations
  - `.streamlit/config.toml` — Theme and security settings

## Run the Clinical Web App
```bash
py -3.12 -m streamlit run app/streamlit_app.py
```

## VS Code Environment
- Notebooks `01_` to `03_`: **Bash (Linux)** kernel
- Notebooks `04_` and `05_`: **Python 3.12** kernel (configured in `.vscode/settings.json`)

## License & Disclaimer
This project is licensed under the [MIT License](LICENSE). The Streamlit application is intended strictly as a clinical decision-support prototype and educational tool, not as an autonomous medical diagnostic system.
