# Breast Cancer ML — Exploratory Analysis & Educational Cytology Demo
**Author:** Ahmed Channoufi

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://breast-cancer-ml-ipwptpxydd62rzmv2t7fy8.streamlit.app/)

**Live Web App:** https://breast-cancer-ml-ipwptpxydd62rzmv2t7fy8.streamlit.app/

End-to-end Data Science & Machine Learning educational project built on the *Breast Cancer Wisconsin (Original)* research dataset: Linux shell acquisition and data cleaning, Principal Component Analysis, leakage-free supervised classification benchmarking, and a multilingual (**English / Français / العربية**) Streamlit educational demo application.

## Project Structure

- `Data/`: Raw downloaded dataset and intermediate shell cleaning stages
- `Results/`: Cleaned dataset ready for analysis and leakage-free modeling
  - `breast_cancer_clean.csv` — 691 observations × 11 columns across 645 unique sample IDs (453 benign, 238 malignant; 16 missing `Bare_Nuclei` entries preserved as `NaN` so imputation happens strictly on training splits)
- `work/`: Sequential Jupyter notebooks covering the full pipeline
  1. `01_Dataset_Download_and_Exploration.ipynb` — Dataset download and initial inspection using Linux CLI tools (Bash)
  2. `02_Data_Quality_Analysis.ipynb` — Missing value (`?`) audit, column validation, and class distribution (Bash)
  3. `03_Data_Cleaning.ipynb` — Deduplication, invalid row filtering, sample-ID audit, and missing-value normalization without global imputation (Bash)
  4. `04_PCA_Exploratory_Analysis.ipynb` — Exploratory Principal Component Analysis (NumPy implementation vs. Scikit-learn `PCA`)
  5. `05_Classification_ML.ipynb` — Sample-ID grouped train/test split (`GroupShuffleSplit`), train-only median imputation (`SimpleImputer`), model benchmarking (Logistic Regression, KNN, SVM, Decision Tree, Random Forest), 5-fold `StratifiedGroupKFold` cross-validation, and model export to `models/`
- `models/`: Deployed inference artifacts
  - `scaler.joblib` — `StandardScaler` fitted on the train-imputed training split
  - `logistic_regression.joblib` — `LogisticRegression` (94.89% grouped holdout accuracy, 93.88% malignant recall; 96.81% ± 1.57% 5-fold `StratifiedGroupKFold` CV)
  - `model_info.json` — Grouped validation metrics, reference cohort means, and SHA-256 checksums
- `app/`: Multilingual Streamlit educational ML demo (Wisconsin study framing, SHA-256 verification, 1-page A4 PDF summary export)
  - `streamlit_app.py` — Interactive UI (9 Wisconsin study cytology features 1–10, demo model estimate gauge, feature contributions, PDF summary export)
  - `model_engine.py` — SHA-256 artifact verification, real-time inference, and RTL/LTR PDF report builder
  - `i18n.py` — Complete English / Français / العربية translations
  - `.streamlit/config.toml` — Theme and security settings

## Run the Educational Demo App
```bash
py -3.12 -m streamlit run app/streamlit_app.py
```

## VS Code Environment
- Notebooks `01_` to `03_`: **Bash (Linux)** kernel
- Notebooks `04_` and `05_`: **Python 3.12** kernel (configured in `.vscode/settings.json`)

## License & Disclaimer
This project is licensed under the [MIT License](LICENSE). The Streamlit application is strictly an educational machine learning demonstration based on historical research features from the Wisconsin Breast Cancer (Original) study and must not be used for clinical or diagnostic decisions.
