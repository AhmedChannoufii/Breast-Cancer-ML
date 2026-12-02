"""Inference engine with SHA-256 artifact verification and strict input validation."""

from __future__ import annotations

import hashlib
import hmac
import html
import json
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
import pymupdf

from i18n import t

FEATURES: list[dict[str, str]] = [
    {
        "key": "Clump_Thickness",
        "group": "architecture",
        "label_fr": "Épaisseur des amas",
        "label_en": "Clump thickness",
        "label_ar": "سماكة التكتلات الخلوية",
        "help_fr": "Épaisseur des amas cellulaires (1 = monocouche normale, 10 = amas multicouches).",
        "help_en": "Cell cluster thickness (1 = normal monolayer, 10 = dense multilayered clumps).",
        "help_ar": "سماكة التكتلات الخلوية (1 = طبقة أحادية طبيعية، 10 = تكتلات متعددة الطبقات وكثيفة).",
    },
    {
        "key": "Uniformity_Cell_Size",
        "group": "architecture",
        "label_fr": "Uniformité de la taille",
        "label_en": "Uniformity of cell size",
        "label_ar": "تجانس حجم الخلايا",
        "help_fr": "Variabilité de la taille des cellules (1 = uniforme, 10 = très hétérogène).",
        "help_en": "Cell size consistency (1 = uniform size, 10 = marked anisocytosis).",
        "help_ar": "تباين حجم الخلايا (1 = حجم متجانس، 10 = تفاوت واضح في الأحجام).",
    },
    {
        "key": "Uniformity_Cell_Shape",
        "group": "architecture",
        "label_fr": "Uniformité de la forme",
        "label_en": "Uniformity of cell shape",
        "label_ar": "تجانس شكل الخلايا",
        "help_fr": "Régularité de la forme des cellules (1 = régulière, 10 = très irrégulière).",
        "help_en": "Cell contour regularity (1 = regular shape, 10 = highly irregular).",
        "help_ar": "انتظام شكل وحدود الخلايا (1 = شكل منتظم، 10 = شكل غير منتظم بشدة).",
    },
    {
        "key": "Marginal_Adhesion",
        "group": "cohesion",
        "label_fr": "Adhésion marginale",
        "label_en": "Marginal adhesion",
        "label_ar": "الالتصاق الحافي",
        "help_fr": "Cohésion entre les cellules (1 = forte cohésion normale, 10 = perte d'adhésion).",
        "help_en": "Intercellular cohesion (1 = strong cohesion, 10 = loss of adhesion).",
        "help_ar": "التماسك بين الخلايا (1 = تماسك طبيعي قوي، 10 = فقدان الالتصاق الخلوي).",
    },
    {
        "key": "Single_Epithelial_Cell_Size",
        "group": "cohesion",
        "label_fr": "Taille épithéliale",
        "label_en": "Single epithelial cell size",
        "label_ar": "حجم الخلية الظهارية المفردة",
        "help_fr": "Taille des cellules épithéliales isolées (1 = normale, 10 = très élargie).",
        "help_en": "Isolated epithelial cell size (1 = normal, 10 = significantly enlarged).",
        "help_ar": "حجم الخلايا الظهارية المعزولة (1 = طبيعي، 10 = تضخم ملحوظ).",
    },
    {
        "key": "Bare_Nuclei",
        "group": "cohesion",
        "label_fr": "Noyaux nus",
        "label_en": "Bare nuclei",
        "label_ar": "النوى العارية",
        "help_fr": "Présence de noyaux sans cytoplasme (1 = absent/rare, 10 = très fréquent).",
        "help_en": "Nuclei stripped of cytoplasm (1 = absent/rare, 10 = very frequent).",
        "help_ar": "وجود نوى مجردة من السيتوبلازم (1 = غائب أو نادر، 10 = شائع جداً).",
    },
    {
        "key": "Bland_Chromatin",
        "group": "nucleus",
        "label_fr": "Chromatine",
        "label_en": "Bland chromatin",
        "label_ar": "تجانس الكروماتين",
        "help_fr": "Aspect de la chromatine nucléaire (1 = fine et uniforme, 10 = grossière/irrégulière).",
        "help_en": "Nuclear chromatin texture (1 = fine/uniform, 10 = coarse/irregular).",
        "help_ar": "مظهر الكروماتين النووي (1 = ناعم ومتجانس، 10 = خشن وغير منتظم).",
    },
    {
        "key": "Normal_Nucleoli",
        "group": "nucleus",
        "label_fr": "Nucléoles normaux",
        "label_en": "Normal nucleoli",
        "label_ar": "النويات الطبيعية",
        "help_fr": "Visibilité et taille des nucléoles (1 = discrets, 10 = très proéminents).",
        "help_en": "Nucleoli visibility and size (1 = inconspicuous, 10 = very prominent).",
        "help_ar": "وضوح وحجم النويات (1 = غير بارزة، 10 = بارزة وكبيرة جداً).",
    },
    {
        "key": "Mitoses",
        "group": "nucleus",
        "label_fr": "Mitoses",
        "label_en": "Mitoses",
        "label_ar": "الانقسامات الخلوية",
        "help_fr": "Activité mitotique observée (1 = rare, 10 = divisions fréquentes).",
        "help_en": "Mitotic activity observed (1 = rare, 10 = frequent cell divisions).",
        "help_ar": "النشاط الانقسامي الملاحظ (1 = نادر، 10 = انقسامات خلوية متكررة).",
    },
]

FEATURE_KEYS: list[str] = [f["key"] for f in FEATURES]

PRESETS: dict[str, dict[str, int]] = {
    "benign": {
        "Clump_Thickness": 2,
        "Uniformity_Cell_Size": 1,
        "Uniformity_Cell_Shape": 1,
        "Marginal_Adhesion": 1,
        "Single_Epithelial_Cell_Size": 2,
        "Bare_Nuclei": 1,
        "Bland_Chromatin": 2,
        "Normal_Nucleoli": 1,
        "Mitoses": 1,
    },
    "borderline": {
        "Clump_Thickness": 5,
        "Uniformity_Cell_Size": 3,
        "Uniformity_Cell_Shape": 3,
        "Marginal_Adhesion": 2,
        "Single_Epithelial_Cell_Size": 3,
        "Bare_Nuclei": 6,
        "Bland_Chromatin": 4,
        "Normal_Nucleoli": 2,
        "Mitoses": 1,
    },
    "malignant": {
        "Clump_Thickness": 8,
        "Uniformity_Cell_Size": 7,
        "Uniformity_Cell_Shape": 8,
        "Marginal_Adhesion": 6,
        "Single_Epithelial_Cell_Size": 5,
        "Bare_Nuclei": 10,
        "Bland_Chromatin": 7,
        "Normal_Nucleoli": 8,
        "Mitoses": 3,
    },
}

DEFAULT_MODELS_DIR = Path(__file__).resolve().parent.parent / "models"


@dataclass
class ModelMetrics:
    """Validation metrics saved during model training."""

    test_accuracy: float
    precision: float
    recall: float
    f1: float
    cv_train_accuracy: float
    cv_test_accuracy: float
    confusion: list[list[int]]


@dataclass
class DiagnosticBundle:
    """Verified pre-trained model, scaler, and reference cohort stats."""

    model_name_fr: str
    model_name_en: str
    sha256_short: str
    n_total: int
    n_benign: int
    n_malignant: int
    benign_means: np.ndarray
    malignant_means: np.ndarray
    scaler: Any
    model: Any
    metrics: ModelMetrics


def _verify_sha256(file_path: Path, expected_digest: str) -> str:
    """Verify SHA-256 digest before deserializing joblib artifacts."""
    if not file_path.exists():
        raise FileNotFoundError(f"Missing required model file: {file_path.name}")
    actual_digest = hashlib.sha256(file_path.read_bytes()).hexdigest()
    if not hmac.compare_digest(actual_digest, expected_digest):
        raise RuntimeError(
            f"Security integrity check failed for {file_path.name}: SHA-256 mismatch."
        )
    return actual_digest


def validate_patient_values(values: dict[str, Any]) -> dict[str, int]:
    """Validate that all 9 cytological scores are integers strictly within [1, 10]."""
    validated: dict[str, int] = {}
    for key in FEATURE_KEYS:
        if key not in values:
            raise ValueError(f"Missing criterion: {key}")
        raw = values[key]
        if isinstance(raw, bool) or not isinstance(raw, (int, np.integer)):
            raise ValueError(f"Invalid type for {key}: expected integer 1..10")
        val = int(raw)
        if not 1 <= val <= 10:
            raise ValueError(f"Out-of-range value for {key}: {val} (must be 1..10)")
        validated[key] = val
    return validated


def load_deployed_model(models_dir: Path | str = DEFAULT_MODELS_DIR) -> DiagnosticBundle:
    """Verify SHA-256 checksums, then load logistic_regression.joblib and scaler.joblib."""
    models_path = Path(models_dir)
    info_file = models_path / "model_info.json"
    if not info_file.exists():
        raise FileNotFoundError(
            f"Modèle introuvable dans {models_path}. "
            "Exécutez d'abord work/05_Classification_ML.ipynb pour exporter logistic_regression.joblib et scaler.joblib."
        )

    with open(info_file, encoding="utf-8") as f:
        info = json.load(f)

    checksums = info.get("sha256", {})
    scaler_path = models_path / "scaler.joblib"
    model_path = models_path / "logistic_regression.joblib"

    if "scaler.joblib" not in checksums or "logistic_regression.joblib" not in checksums:
        raise RuntimeError("Missing SHA-256 checksums in model_info.json.")

    _verify_sha256(scaler_path, checksums["scaler.joblib"])
    model_digest = _verify_sha256(model_path, checksums["logistic_regression.joblib"])

    scaler = joblib.load(scaler_path)
    model = joblib.load(model_path)

    return DiagnosticBundle(
        model_name_fr=str(info["model_name_fr"]),
        model_name_en=str(info["model_name_en"]),
        sha256_short=model_digest[:12],
        n_total=int(info["n_total"]),
        n_benign=int(info["n_benign"]),
        n_malignant=int(info["n_malignant"]),
        benign_means=np.array(info["benign_means"], dtype=float),
        malignant_means=np.array(info["malignant_means"], dtype=float),
        scaler=scaler,
        model=model,
        metrics=ModelMetrics(**info["metrics"]),
    )


def analyze_patient(
    bundle: DiagnosticBundle,
    values: dict[str, int],
    lang: str = "fr",
) -> dict[str, Any]:
    """Validate inputs, scale with deployed scaler, and compute malignancy probability."""
    clean_values = validate_patient_values(values)
    x_row = np.array([[float(clean_values[k]) for k in FEATURE_KEYS]])
    x_scaled = bundle.scaler.transform(x_row)

    probs = bundle.model.predict_proba(x_scaled)[0]
    prob_benign = float(probs[0] * 100)
    prob_malignant = float(probs[1] * 100)

    is_malignant_pred = prob_malignant >= 50.0
    if prob_malignant >= 70.0:
        risk_tier = "high"
    elif prob_malignant >= 30.0:
        risk_tier = "moderate"
    else:
        risk_tier = "low"

    prediction_label = t(lang, "class_malignant" if is_malignant_pred else "class_benign")
    raw_impacts = x_scaled[0] * bundle.model.coef_[0]

    col_crit = t(lang, "col_criterion")
    col_imp = t(lang, "col_impact")
    col_pat = t(lang, "col_patient")
    col_ben = t(lang, "col_benign_mean")
    col_mal = t(lang, "col_malignant_mean")
    col_stat = t(lang, "col_status")

    rows = []
    for idx, feat in enumerate(FEATURES):
        val = clean_values[feat["key"]]
        b_mean = float(bundle.benign_means[idx])
        m_mean = float(bundle.malignant_means[idx])
        impact = float(round(raw_impacts[idx], 2))

        if val >= 7:
            statut = t(lang, "status_high")
        elif val >= 4:
            statut = t(lang, "status_mod")
        else:
            statut = t(lang, "status_normal")

        rows.append(
            {
                col_crit: feat[f"label_{lang}"],
                col_imp: impact,
                col_pat: val,
                col_ben: round(b_mean, 1),
                col_mal: round(m_mean, 1),
                col_stat: statut,
            }
        )

    factors_df = pd.DataFrame(rows).sort_values(col_imp, ascending=False).reset_index(drop=True)

    return {
        "prediction_label": prediction_label,
        "prob_benign": prob_benign,
        "prob_malignant": prob_malignant,
        "risk_tier": risk_tier,
        "factors_df": factors_df,
    }


def get_model_display_name(bundle: DiagnosticBundle, lang: str) -> str:
    """Return the localized display name for the single deployed Logistic Regression model."""
    if lang == "en":
        return bundle.model_name_en
    if lang == "ar":
        return "الانحدار اللوجستي (Logistic Regression)"
    return bundle.model_name_fr


def build_clinical_report_pdf(
    bundle: DiagnosticBundle,
    lang: str,
    values: dict[str, int],
    result: dict[str, Any],
) -> bytes:
    """Create a 1-page clinical A4 PDF report with prayer, Quranic verse, and advisory note."""
    clean_values = validate_patient_values(values)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    model_name = get_model_display_name(bundle, lang)
    is_rtl = lang == "ar"
    wrapper_dir = "rtl" if is_rtl else "ltr"
    text_align = "right" if is_rtl else "left"
    safety_border = "border-right: 3px solid #1D4ED8;" if is_rtl else "border-left: 3px solid #1D4ED8;"
    date_label = "التاريخ" if is_rtl else "Date"
    verse_style = "font-style: normal;" if is_rtl else "font-style: italic;"

    tier_colors = {
        "high": ("#FEF2F2", "#DC2626"),
        "moderate": ("#FFFBEB", "#D97706"),
        "low": ("#ECFDF5", "#059669"),
    }
    card_bg, card_accent = tier_colors[result["risk_tier"]]

    rows_html = []
    for idx, feat in enumerate(FEATURES):
        val = clean_values[feat["key"]]
        b_mean = round(float(bundle.benign_means[idx]), 1)
        m_mean = round(float(bundle.malignant_means[idx]), 1)
        if val >= 7:
            statut = t(lang, "status_high")
            st_color = "#DC2626"
        elif val >= 4:
            statut = t(lang, "status_mod")
            st_color = "#D97706"
        else:
            statut = t(lang, "status_normal")
            st_color = "#059669"

        row_bg = "#F8FAFC" if idx % 2 == 0 else "#FFFFFF"
        rows_html.append(
            f"<tr style='background:{row_bg};'>"
            f"<td style='padding:5px 8px; border-bottom:1px solid #E2E8F0; text-align:{text_align};'>{html.escape(feat[f'label_{lang}'])}</td>"
            f"<td style='padding:5px 8px; border-bottom:1px solid #E2E8F0; text-align:center; font-weight:bold;'><span dir='ltr'>{val} / 10</span></td>"
            f"<td style='padding:5px 8px; border-bottom:1px solid #E2E8F0; text-align:center; color:#475569;'><span dir='ltr'>{b_mean}</span></td>"
            f"<td style='padding:5px 8px; border-bottom:1px solid #E2E8F0; text-align:center; color:#475569;'><span dir='ltr'>{m_mean}</span></td>"
            f"<td style='padding:5px 8px; border-bottom:1px solid #E2E8F0; text-align:center; color:{st_color}; font-weight:bold;'>{html.escape(statut)}</td>"
            f"</tr>"
        )

    sep_mark = " &nbsp;\u200f|\u200f&nbsp; " if is_rtl else " &nbsp;|&nbsp; "
    ts_display = f"\u202a{html.escape(timestamp)}\u202c" if is_rtl else html.escape(timestamp)
    sha_display = f"\u202a{html.escape(bundle.sha256_short)}\u202c" if is_rtl else html.escape(bundle.sha256_short)
    model_display = (
        f"\u200f{html.escape(model_name).replace('(Logistic Regression)', '(\u202aLogistic Regression\u202c)')}\u200f"
        if is_rtl
        else html.escape(model_name)
    )

    html_doc = f"""
    <div dir="{wrapper_dir}" style="font-family: sans-serif; color: #0F172A; font-size: 10px; line-height: 1.4;">
      <div style="border-bottom: 2px solid #0F766E; padding-bottom: 8px; margin-bottom: 10px;">
        <div style="font-size: 15px; font-weight: bold; color: #0F766E;">
          {html.escape(t(lang, "report_header"))}
        </div>
        <div style="font-size: 9px; color: #475569; margin-top: 3px;">
          {html.escape(date_label)} : {ts_display}{sep_mark}{html.escape(t(lang, "model_label"))} : {model_display}{sep_mark}SHA-256 : {sha_display}
        </div>
      </div>

      <div style="background: #EFF6FF; {safety_border} padding: 7px 10px; margin-bottom: 10px;">
        <div style="font-weight: bold; color: #1E3A8A; margin-bottom: 2px;">
          {html.escape(t(lang, "safety_title"))}
        </div>
        <div style="font-size: 9px; color: #1E40AF;">
          {html.escape(t(lang, "safety_body"))}
        </div>
      </div>

      <table style="width: 100%; border-collapse: collapse; margin-bottom: 10px;">
        <tr>
          <td style="width: 34%; background:{card_bg}; border:1px solid {card_accent}; padding: 8px; text-align: center;">
            <div style="font-size: 8.5px; color:#475569;">{html.escape(t(lang, "metric_class"))}</div>
            <div style="font-size: 13px; font-weight: bold; color:{card_accent}; margin-top:2px;">
              {html.escape(result["prediction_label"])}
            </div>
          </td>
          <td style="width: 33%; background:#F8FAFC; border:1px solid #CBD5E1; padding: 8px; text-align: center;">
            <div style="font-size: 8.5px; color:#475569;">{html.escape(t(lang, "metric_mal"))}</div>
            <div style="font-size: 13px; font-weight: bold; color:#DC2626; margin-top:2px;">
              <span dir="ltr">{result["prob_malignant"]:.1f} %</span>
            </div>
          </td>
          <td style="width: 33%; background:#F8FAFC; border:1px solid #CBD5E1; padding: 8px; text-align: center;">
            <div style="font-size: 8.5px; color:#475569;">{html.escape(t(lang, "metric_ben"))}</div>
            <div style="font-size: 13px; font-weight: bold; color:#059669; margin-top:2px;">
              <span dir="ltr">{result["prob_benign"]:.1f} %</span>
            </div>
          </td>
        </tr>
      </table>

      <div style="font-weight: bold; font-size: 11px; color: #0F172A; margin-bottom: 4px;">
        {html.escape(t(lang, "inputs_header"))}
      </div>
      <table style="width: 100%; border-collapse: collapse; font-size: 9.5px; margin-bottom: 12px;">
        <thead>
          <tr style="background:#E2E8F0; color:#0F172A;">
            <th style="padding:5px 8px; text-align:{text_align};">{html.escape(t(lang, "col_criterion"))}</th>
            <th style="padding:5px 8px; text-align:center;">{html.escape(t(lang, "col_patient"))}</th>
            <th style="padding:5px 8px; text-align:center;">{html.escape(t(lang, "col_benign_mean"))}</th>
            <th style="padding:5px 8px; text-align:center;">{html.escape(t(lang, "col_malignant_mean"))}</th>
            <th style="padding:5px 8px; text-align:center;">{html.escape(t(lang, "col_status"))}</th>
          </tr>
        </thead>
        <tbody>
          {"".join(rows_html)}
        </tbody>
      </table>

      <div style="background: #F0FDFA; border: 1px solid #99F6E4; padding: 9px 12px; margin-bottom: 14px; text-align: center;">
        <div style="font-size: 9px; font-weight: bold; color: #0F766E; margin-bottom: 4px;">
          {html.escape(t(lang, "prayer_heading"))}
        </div>
        <div dir="rtl" style="font-size: 14px; color: #0F172A; margin-bottom: 4px;">
          {html.escape(t(lang, "quran_arabic"))}
        </div>
        <div style="font-size: 9px; {verse_style} color: #334155; margin-bottom: 4px;">
          {html.escape(t(lang, "quran_translation"))}
        </div>
        <div style="font-size: 9.5px; font-weight: bold; color: #0F766E;">
          {html.escape(t(lang, "patient_prayer"))}
        </div>
      </div>

      <div style="font-size: 8.5px; color: #64748B; text-align: center; padding-top: 4px;">
        {html.escape(t(lang, "report_signoff"))}
      </div>
    </div>
    """

    doc = pymupdf.open()
    page = doc.new_page(width=595, height=842)
    rect = pymupdf.Rect(34, 30, 561, 812)
    spare_height, _ = page.insert_htmlbox(rect, html_doc)
    if spare_height < 0:
        raise RuntimeError("PDF layout overflowed single A4 page.")
    return doc.tobytes(deflate=True)
