"""OncoAssist — Bilingual (FR/EN) Clinical Cytology Decision Support App."""

import pandas as pd
import streamlit as st

from i18n import PRESET_LABELS, t
from model_engine import (
    DEFAULT_MODELS_DIR,
    FEATURE_KEYS,
    FEATURES,
    PRESETS,
    analyze_patient,
    build_clinical_report_pdf,
    get_model_display_name,
    load_deployed_model,
)

LANG_OPTIONS: dict[str, str] = {
    "Français": "fr",
    "English": "en",
    "العربية": "ar",
}

# Initialize language state once before set_page_config
if "lang_choice" not in st.session_state:
    st.session_state["lang_choice"] = "English"
if "confirm_export" not in st.session_state:
    st.session_state["confirm_export"] = False

active_lang: str = LANG_OPTIONS.get(st.session_state["lang_choice"], "en")

st.set_page_config(
    page_title=t(active_lang, "page_title"),
    page_icon=":material/biotech:",
    layout="wide",
)


@st.cache_resource(max_entries=2)
def get_diagnostic_bundle():
    """Vérifie SHA-256 et charge le scaler + logistic_regression.joblib depuis models/."""
    return load_deployed_model(DEFAULT_MODELS_DIR)


def apply_preset(preset_values: dict[str, int]) -> None:
    """Met à jour les 9 critères cellulaires et réinitialise la confirmation d'export."""
    for key, val in preset_values.items():
        st.session_state[f"feat_{key}"] = val
    st.session_state["confirm_export"] = False


def clear_patient_session(toast_msg: str) -> None:
    """Efface le dossier patient en cours (confidentialité) et réinitialise à 1."""
    for key in FEATURE_KEYS:
        st.session_state[f"feat_{key}"] = 1
    st.session_state["confirm_export"] = False
    st.toast(toast_msg, icon=":material/delete_sweep:")


# Initialize the 9 cytological criteria once
default_case = PRESETS["benign"]
for feat_key in FEATURE_KEYS:
    if f"feat_{feat_key}" not in st.session_state:
        st.session_state[f"feat_{feat_key}"] = default_case[feat_key]

bundle = get_diagnostic_bundle()
deployed_model_name = get_model_display_name(bundle, active_lang)

# --- Sidebar: clinical presets & security ---
with st.sidebar:
    st.subheader(t(active_lang, "sidebar_header"), icon=":material/shield:")
    st.markdown(f"**{t(active_lang, 'presets_title')}**")

    for preset_id, preset_vals in PRESETS.items():
        st.button(
            PRESET_LABELS[preset_id][active_lang],
            key=f"btn_{preset_id}",
            width="stretch",
            on_click=apply_preset,
            args=(preset_vals,),
        )

    st.button(
        t(active_lang, "reset_btn"),
        key="btn_reset",
        icon=":material/delete_sweep:",
        width="stretch",
        on_click=clear_patient_session,
        args=(t(active_lang, "clear_toast"),),
    )

    st.space("small")
    st.caption(t(active_lang, "security_note"))
    st.caption(
        t(
            active_lang,
            "dataset_caption",
            total=bundle.n_total,
            benign=bundle.n_benign,
            malignant=bundle.n_malignant,
        )
    )

# --- Header + Language selector (FR / EN / AR) ---
col_head, col_lang = st.columns([3.3, 1.6], vertical_alignment="center")

with col_lang:
    st.segmented_control(
        "Language / Langue / اللغة",
        options=list(LANG_OPTIONS.keys()),
        required=True,
        key="lang_choice",
        label_visibility="collapsed",
        width="stretch",
    )

active_lang = LANG_OPTIONS.get(st.session_state["lang_choice"], "fr")
deployed_model_name = get_model_display_name(bundle, active_lang)

with col_head:
    st.title(t(active_lang, "title"), icon=":material/biotech:")
    with st.container(horizontal=True):
        st.badge(t(active_lang, "badge_medical"), icon=":material/medical_services:", color="blue")
        st.badge(
            t(active_lang, "badge_model", model=deployed_model_name),
            icon=":material/neurology:",
            color="green",
        )
        st.badge(
            t(active_lang, "badge_security", sha=bundle.sha256_short),
            icon=":material/verified_user:",
            color="gray",
        )

st.caption(t(active_lang, "subtitle"))

# --- Human-in-the-Loop safety banner visible on load ---
st.info(
    t(active_lang, "safety_body"),
    title=t(active_lang, "safety_title"),
    icon=":material/gavel:",
)

# --- Real-time inference with strict input validation ---
patient_values = {k: int(st.session_state[f"feat_{k}"]) for k in FEATURE_KEYS}
result = analyze_patient(bundle, patient_values, lang=active_lang)
prob_mal = result["prob_malignant"]
prob_ben = result["prob_benign"]
factors_df = result["factors_df"]

elevated_count = sum(1 for v in patient_values.values() if v >= 4)
total_score = sum(patient_values.values())

# --- Row 1: Criterion inputs (left) & probabilistic verdict (right) ---
col_inputs, col_verdict = st.columns([1.05, 1.2], gap="large")

with col_inputs:
    with st.container(border=True):
        st.subheader(t(active_lang, "inputs_header"), icon=":material/labs:")
        st.caption(t(active_lang, "inputs_caption"))

        with st.container(horizontal=True):
            badge_color = "red" if elevated_count >= 5 else ("orange" if elevated_count >= 2 else "green")
            st.badge(
                t(active_lang, "summary_badge_abnormal", count=elevated_count),
                icon=":material/analytics:",
                color=badge_color,
            )
            st.badge(
                t(active_lang, "summary_badge_score", score=total_score),
                icon=":material/calculate:",
                color="gray",
            )

        group_titles = [
            ("architecture", t(active_lang, "group_architecture")),
            ("cohesion", t(active_lang, "group_cohesion")),
            ("nucleus", t(active_lang, "group_nucleus")),
        ]
        for group_key, group_title in group_titles:
            st.markdown(f"**{group_title}**")
            group_feats = [f for f in FEATURES if f["group"] == group_key]
            g_cols = st.columns(3, gap="small")
            for col_slot, feat in zip(g_cols, group_feats):
                with col_slot:
                    st.slider(
                        feat[f"label_{active_lang}"],
                        min_value=1,
                        max_value=10,
                        step=1,
                        key=f"feat_{feat['key']}",
                        help=feat[f"help_{active_lang}"],
                    )

with col_verdict:
    with st.container(border=True):
        st.subheader(t(active_lang, "results_header"), icon=":material/monitoring:")

        if result["risk_tier"] == "high":
            st.error(
                t(active_lang, "alert_high_body"),
                title=t(active_lang, "alert_high_title"),
                icon=":material/error:",
            )
        elif result["risk_tier"] == "moderate":
            st.warning(
                t(active_lang, "alert_mod_body"),
                title=t(active_lang, "alert_mod_title"),
                icon=":material/warning:",
            )
        else:
            st.success(
                t(active_lang, "alert_low_body"),
                title=t(active_lang, "alert_low_title"),
                icon=":material/check_circle:",
            )

        with st.container(horizontal=True):
            st.metric(
                t(active_lang, "metric_class"),
                result["prediction_label"],
                border=True,
                height="stretch",
            )
            st.metric(
                t(active_lang, "metric_mal"),
                f"{prob_mal:.1f} %",
                border=True,
                height="stretch",
            )
            st.metric(
                t(active_lang, "metric_ben"),
                f"{prob_ben:.1f} %",
                border=True,
                height="stretch",
            )

        gauge_spec = {
            "tooltip": {"formatter": "{b} : {c} %"},
            "series": [
                {
                    "type": "gauge",
                    "startAngle": 180,
                    "endAngle": 0,
                    "center": ["50%", "76%"],
                    "radius": "108%",
                    "min": 0,
                    "max": 100,
                    "splitNumber": 5,
                    "axisLine": {
                        "lineStyle": {
                            "width": 16,
                            "color": [
                                [0.3, "#059669"],
                                [0.7, "#D97706"],
                                [1.0, "#DC2626"],
                            ],
                        }
                    },
                    "pointer": {"length": "58%", "width": 5},
                    "axisTick": {"distance": -16, "length": 6},
                    "splitLine": {"distance": -16, "length": 14},
                    "axisLabel": {"distance": 20, "fontSize": 11},
                    "title": {"offsetCenter": [0, "-12%"], "fontSize": 13},
                    "detail": {
                        "valueAnimation": True,
                        "formatter": "{value} %",
                        "fontSize": 22,
                        "fontWeight": "bold",
                        "offsetCenter": [0, "18%"],
                    },
                    "data": [
                        {
                            "value": round(prob_mal, 1),
                            "name": t(active_lang, "gauge_name"),
                        }
                    ],
                }
            ],
        }
        st.echarts_chart(
            gauge_spec,
            height=225,
            key="risk_gauge",
            alt=t(active_lang, "gauge_alt", prob=prob_mal),
        )

        confirmed = st.checkbox(
            t(active_lang, "confirm_export"),
            key="confirm_export",
        )
        report_pdf = build_clinical_report_pdf(bundle, active_lang, patient_values, result)
        st.download_button(
            t(active_lang, "download_btn"),
            data=report_pdf,
            file_name=t(active_lang, "download_file"),
            mime="application/pdf",
            icon=":material/picture_as_pdf:",
            width="stretch",
            disabled=not confirmed,
            key="btn_download_report",
        )

# --- Row 2: Explainability & cohort comparison (full balanced width) ---
with st.container(border=True):
    st.subheader(t(active_lang, "explain_header"), icon=":material/analytics:")
    col_chart, col_table = st.columns([1.0, 1.15], gap="large")

    col_crit = t(active_lang, "col_criterion")
    col_imp = t(active_lang, "col_impact")
    col_pat = t(active_lang, "col_patient")
    col_ben = t(active_lang, "col_benign_mean")
    col_mal = t(active_lang, "col_malignant_mean")
    col_stat = t(active_lang, "col_status")

    with col_chart:
        st.markdown(f"**{t(active_lang, 'chart_title')}**")
        st.caption(t(active_lang, "chart_caption"))

        chart_df = factors_df[[col_crit, col_imp, col_pat]].sort_values(col_imp, ascending=True)
        bar_spec = {
            "tooltip": {"trigger": "axis", "axisPointer": {"type": "shadow"}},
            "grid": {"left": 24, "right": 28, "top": 12, "bottom": 28, "containLabel": True},
            "dataset": {"source": chart_df},
            "xAxis": {"type": "value", "name": t(active_lang, "chart_xaxis")},
            "yAxis": {"type": "category"},
            "visualMap": {
                "show": False,
                "dimension": 1,
                "pieces": [
                    {"gt": 0, "color": "#DC2626"},
                    {"lte": 0, "color": "#059669"},
                ],
            },
            "series": [
                {
                    "type": "bar",
                    "encode": {
                        "x": col_imp,
                        "y": col_crit,
                        "tooltip": [col_crit, col_imp, col_pat],
                    },
                    "barMaxWidth": 18,
                }
            ],
        }
        st.echarts_chart(
            bar_spec,
            height=330,
            key="factors_chart",
            alt=t(active_lang, "chart_alt"),
        )

    with col_table:
        st.markdown(f"**{t(active_lang, 'table_title')}**")
        st.dataframe(
            factors_df[[col_crit, col_pat, col_ben, col_mal, col_stat]],
            hide_index=True,
            height=360,
            column_config={
                col_pat: st.column_config.ProgressColumn(
                    col_pat,
                    min_value=1,
                    max_value=10,
                    format="%d / 10",
                ),
            },
            alt=t(active_lang, "table_alt"),
        )

# --- Statistical validation (rendered only when expanded) ---
perf_expander = st.expander(
    t(active_lang, "expander_title", model=deployed_model_name),
    icon=":material/verified:",
    on_change="rerun",
)
if perf_expander.open:
    m = bundle.metrics
    with st.container(horizontal=True):
        st.metric(t(active_lang, "val_acc"), f"{m.test_accuracy:.2f} %", border=True, height="stretch")
        st.metric(t(active_lang, "val_recall"), f"{m.recall:.2f} %", border=True, height="stretch")
        st.metric(t(active_lang, "val_prec"), f"{m.precision:.2f} %", border=True, height="stretch")
        st.metric(t(active_lang, "val_cv"), f"{m.cv_test_accuracy:.2f} %", border=True, height="stretch")

    cm_df = pd.DataFrame(
        m.confusion,
        index=[t(active_lang, "cm_row_ben"), t(active_lang, "cm_row_mal")],
        columns=[t(active_lang, "cm_col_ben"), t(active_lang, "cm_col_mal")],
    )
    st.markdown(f"**{t(active_lang, 'cm_title')}**")
    st.dataframe(cm_df, alt=t(active_lang, "cm_alt"))

# --- Spiritual support & Quranic verse ---
with st.container(border=True):
    st.markdown(f"**{t(active_lang, 'prayer_heading')}**")
    st.markdown(
        f"بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ  \n"
        f"{t(active_lang, 'quran_arabic')}  \n"
        f"*{t(active_lang, 'quran_translation')}*"
    )
    st.caption(t(active_lang, "patient_prayer"))
