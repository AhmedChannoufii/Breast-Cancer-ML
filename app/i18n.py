"""Internationalization (FR / EN / AR) strings for OncoAssist educational demo."""

from __future__ import annotations

TRANSLATIONS: dict[str, dict[str, str]] = {
    "fr": {
        "page_title": "OncoAssist — Démo éducative ML en cytologie",
        "title": "Démo éducative ML en cytologie mammaire",
        "subtitle": (
            "Explorez les 9 caractéristiques cytologiques notées (échelle 1 à 10) sur des échantillons FNA "
            "mammaires de l'étude originale du Wisconsin pour observer l'estimation de ce modèle de démonstration "
            "et les facteurs déterminants."
        ),
        "badge_educational": "Démo éducative · Étude Wisconsin FNA",
        "badge_model": "Modèle déployé : {model}",
        "badge_security": "Intégrité vérifiée · SHA-256 ({sha})",
        "safety_title": "Démonstration éducative et de recherche — Ne pas utiliser en clinique",
        "safety_body": (
            "Cette application est une démonstration éducative de Machine Learning basée sur le jeu de données "
            "historique Wisconsin Breast Cancer (Original). Les 9 scores (1–10) proviennent de cette étude de "
            "recherche et ne figurent pas en routine dans les comptes-rendus cliniques de biopsie FNA. "
            "Les pourcentages affichés sont des estimations du modèle pour cette démo uniquement et ne doivent "
            "jamais guider une décision médicale."
        ),
        "lang_label": "Langue",
        "sidebar_header": "Cas démo & sécurité",
        "model_label": "Modèle déployé",
        "presets_title": "Profils exemples (étude Wisconsin)",
        "reset_btn": "Réinitialiser les valeurs de démo",
        "clear_toast": "Valeurs de démonstration réinitialisées à 1.",
        "security_note": (
            "Sécurité active : vérification SHA-256 des artefacts, validation stricte (1–10), "
            "protection XSRF, télémétrie désactivée et masquage des traces serveur."
        ),
        "dataset_caption": (
            "Jeu Wisconsin : {total} observations ({unique_ids} IDs uniques · {benign} bénignes, {malignant} malignes · "
            "Bare Nuclei manquants imputés sur train uniquement)."
        ),
        "inputs_header": "Caractéristiques cytologiques de l'étude Wisconsin (1 à 10)",
        "inputs_caption": "Critères notés sur prélèvements FNA dans l'étude Wisconsin (1 = normal · 10 = atypies marquées)",
        "summary_badge_abnormal": "{count} / 9 critères élevés (≥ 4)",
        "summary_badge_score": "Score cumulé : {score} / 90",
        "group_architecture": "1. Architecture cellulaire",
        "group_cohesion": "2. Cohésion & cytoplasme",
        "group_nucleus": "3. Noyau & prolifération",
        "results_header": "Estimation du modèle pour la démo (illustrative)",
        "alert_high_title": "Estimation élevée vers la classe maligne (démo)",
        "alert_high_body": (
            "Pour ces valeurs simulées, le modèle estime une forte ressemblance avec les profils malins "
            "de l'étude Wisconsin. Résultat purement pédagogique — non destiné à un usage clinique."
        ),
        "alert_mod_title": "Zone intermédiaire du modèle (démo)",
        "alert_mod_body": (
            "Profil cytologique intermédiaire dans l'espace de l'étude Wisconsin où l'incertitude du modèle "
            "est plus élevée. Illustration pédagogique uniquement."
        ),
        "alert_low_title": "Estimation orientée vers la classe bénigne (démo)",
        "alert_low_body": (
            "Pour ces valeurs simulées, le modèle estime une ressemblance avec les profils bénins de l'étude "
            "Wisconsin. Résultat purement pédagogique — non destiné à un usage clinique."
        ),
        "metric_class": "Classe estimée (démo)",
        "metric_mal": "Estimation modèle : Malin (démo)",
        "metric_ben": "Estimation modèle : Bénin (démo)",
        "class_malignant": "Maligne (4)",
        "class_benign": "Bénigne (2)",
        "gauge_name": "Estimation du modèle (démo)",
        "gauge_alt": "Jauge affichant l'estimation du modèle de démo à {prob:.1f} pour cent",
        "confirm_export": (
            "Je comprends qu'il s'agit d'une démonstration éducative sur l'étude Wisconsin "
            "(scores non issus de rapports cliniques courants ; estimation de démo sans valeur médicale)."
        ),
        "download_btn": "Exporter le résumé de démo (.pdf)",
        "download_file": "oncoassist_demo_summary_fr.pdf",
        "prayer_heading": "Soutien spirituel & rétablissement",
        "quran_arabic": "وَإِذَا مَرِضْتُ فَهُوَ يَشْفِينِ",
        "quran_translation": "« Et quand je suis malade, c'est Lui qui me guérit. » — Coran, Sourate Ash-Shu'ara (26:80)",
        "patient_prayer": "Qu'Allah vienne en aide au patient, lui accorde force, sérénité et un prompt rétablissement.",
        "explain_header": "Explicabilité & référence de l'étude Wisconsin",
        "chart_title": "Contributions des caractéristiques à l'estimation",
        "chart_caption": "Rouge (+) = oriente vers la classe maligne · Vert (-) = oriente vers la classe bénigne",
        "chart_alt": "Graphique en barres des contributions des critères vers bénigne ou maligne",
        "chart_xaxis": "Impact",
        "table_title": "Comparaison aux moyennes du jeu Wisconsin",
        "table_alt": "Tableau comparatif des 9 scores saisis par rapport aux moyennes bénignes et malignes de l'étude",
        "col_criterion": "Critère",
        "col_impact": "Impact",
        "col_patient": "Échantillon (/10)",
        "col_benign_mean": "Moy. bénins",
        "col_malignant_mean": "Moy. malins",
        "col_status": "Niveau",
        "status_high": "Élevé",
        "status_mod": "Modéré",
        "status_normal": "Normal",
        "expander_title": "Validation statistique sans fuite de données ({model})",
        "val_acc": "Exactitude test groupé ({n_test} cas)",
        "val_recall": "Sensibilité / Recall",
        "val_prec": "Précision (Maligne)",
        "val_cv": "CV 5-Fold groupée (IDs)",
        "cm_title": "Matrice de confusion (test groupé par ID · {n_test} cas · 0 chevauchement)",
        "cm_alt": "Matrice de confusion sur le jeu de test groupé par Sample ID",
        "cm_row_ben": "Réel : Bénigne (2)",
        "cm_row_mal": "Réel : Maligne (4)",
        "cm_col_ben": "Prédit : Bénigne (2)",
        "cm_col_mal": "Prédit : Maligne (4)",
        "report_header": "RÉSUMÉ PÉDAGOGIQUE DE DÉMONSTRATION ML — ÉTUDE WISCONSIN (FNA)",
        "report_signoff": "Document généré par une démo éducative sur des scores historiques de recherche — sans aucune valeur diagnostique ou clinique.",
    },
    "en": {
        "page_title": "OncoAssist — Educational Breast Cytology ML Demo",
        "title": "Breast cytology ML educational demo",
        "subtitle": (
            "Adjust the 9 cytology features scored (1–10 scale) on breast FNA samples in the original Wisconsin "
            "research study to explore this demo model's estimate and key feature contributions."
        ),
        "badge_educational": "Educational Demo · Wisconsin FNA Study",
        "badge_model": "Deployed model: {model}",
        "badge_security": "Integrity verified · SHA-256 ({sha})",
        "safety_title": "Educational research demo — Not for clinical diagnosis",
        "safety_body": (
            "This interactive application is an educational machine learning demonstration built on the historical "
            "Wisconsin Breast Cancer (Original) research dataset. The nine 1–10 cytology features were scored for "
            "that study and are not routinely available in standard FNA biopsy reports. Displayed percentages are "
            "illustrative model estimates for the demo only and must never be used for clinical decisions."
        ),
        "lang_label": "Language",
        "sidebar_header": "Demo presets & security",
        "model_label": "Deployed model",
        "presets_title": "Wisconsin study example cases",
        "reset_btn": "Reset demo inputs",
        "clear_toast": "Demo feature inputs reset to baseline (1).",
        "security_note": (
            "Security controls active: SHA-256 artifact check, strict 1–10 validation, "
            "XSRF protection, telemetry disabled, and server trace redaction."
        ),
        "dataset_caption": (
            "Wisconsin dataset: {total} records across {unique_ids} unique sample IDs ({benign} benign, {malignant} "
            "malignant · missing Bare Nuclei imputed on train split only)."
        ),
        "inputs_header": "Wisconsin study cytology features (1 to 10)",
        "inputs_caption": "Features scored on breast FNA samples in the Wisconsin study (1 = normal · 10 = marked atypia)",
        "summary_badge_abnormal": "{count} / 9 elevated features (≥ 4)",
        "summary_badge_score": "Total feature score: {score} / 90",
        "group_architecture": "1. Cellular architecture",
        "group_cohesion": "2. Cohesion & cytoplasm",
        "group_nucleus": "3. Nucleus & proliferation",
        "results_header": "Model estimate for the demo (illustrative)",
        "alert_high_title": "Model estimate leans malignant (demo)",
        "alert_high_body": (
            "For these feature values, the demo model estimates strong similarity to malignant profiles in the "
            "Wisconsin study. Educational output only — not for clinical use."
        ),
        "alert_mod_title": "Intermediate model estimate zone (demo)",
        "alert_mod_body": (
            "These simulated feature values fall in an intermediate region of the Wisconsin dataset where model "
            "uncertainty is higher. Educational illustration only."
        ),
        "alert_low_title": "Model estimate leans benign (demo)",
        "alert_low_body": (
            "For these feature values, the demo model estimates similarity to benign profiles in the Wisconsin study. "
            "Educational output only — not for clinical use."
        ),
        "metric_class": "Demo model prediction",
        "metric_mal": "Model estimate: Malignant (demo)",
        "metric_ben": "Model estimate: Benign (demo)",
        "class_malignant": "Malignant (4)",
        "class_benign": "Benign (2)",
        "gauge_name": "Model estimate (demo)",
        "gauge_alt": "Gauge displaying the demo model estimate of {prob:.1f} percent malignancy",
        "confirm_export": (
            "I understand this is an educational demo built on the Wisconsin research dataset "
            "(1–10 scores are study features, and outputs are illustrative demo estimates with no clinical validity)."
        ),
        "download_btn": "Export demo summary (.pdf)",
        "download_file": "oncoassist_demo_summary_en.pdf",
        "prayer_heading": "Compassion & Healing Prayer",
        "quran_arabic": "وَإِذَا مَرِضْتُ فَهُوَ يَشْفِينِ",
        "quran_translation": "\"And when I am ill, it is He who cures me.\" — Qur'an, Surah Ash-Shu'ara (26:80)",
        "patient_prayer": "May God help the patient, ease their burden, and grant them a swift and complete recovery.",
        "explain_header": "Explainability & Wisconsin cohort reference",
        "chart_title": "Feature contributions to model estimate",
        "chart_caption": "Red (+) = pushes estimate toward malignant · Green (-) = pushes toward benign",
        "chart_alt": "Bar chart of cytology feature contributions toward benign or malignant",
        "chart_xaxis": "Impact",
        "table_title": "Comparison with Wisconsin study averages",
        "table_alt": "Comparison table of demo inputs against Wisconsin study benign and malignant averages",
        "col_criterion": "Feature",
        "col_impact": "Impact",
        "col_patient": "Sample (/10)",
        "col_benign_mean": "Benign avg",
        "col_malignant_mean": "Malignant avg",
        "col_status": "Level",
        "status_high": "High",
        "status_mod": "Moderate",
        "status_normal": "Normal",
        "expander_title": "Leakage-free validation metrics ({model})",
        "val_acc": "Grouped holdout accuracy ({n_test} cases)",
        "val_recall": "Sensitivity / Recall",
        "val_prec": "Precision (Malignant)",
        "val_cv": "5-Fold Grouped CV",
        "cm_title": "Confusion matrix (sample-ID grouped holdout · {n_test} cases · 0 ID overlap)",
        "cm_alt": "Confusion matrix on sample-ID grouped holdout test set",
        "cm_row_ben": "Actual: Benign (2)",
        "cm_row_mal": "Actual: Malignant (4)",
        "cm_col_ben": "Pred: Benign (2)",
        "cm_col_mal": "Pred: Malignant (4)",
        "report_header": "EDUCATIONAL ML DEMO SUMMARY — WISCONSIN BREAST CYTOLOGY STUDY",
        "report_signoff": "Educational demonstration output generated from Wisconsin research study features — not for clinical or diagnostic use.",
    },
    "ar": {
        "page_title": "OncoAssist — عرض تعليمي لتعلّم الآلة في علم الخلايا",
        "title": "عرض تعليمي لتصنيف الخلايا الثديية (ML)",
        "subtitle": (
            "اضبط السمات الخلوية التسع المُقيّمة (مقياس 1 إلى 10) على عينات FNA للثدي في دراسة ويسكونسن البحثية "
            "الأصلية لاستكشاف تقدير نموذج العرض والعوامل المؤثرة."
        ),
        "badge_educational": "عرض تعليمي · دراسة ويسكونسن FNA",
        "badge_model": "النموذج المعتمد: {model}",
        "badge_security": "سلامة الملفات مؤكدة · SHA-256 ({sha})",
        "safety_title": "عرض تعليمي وبحثي فقط — غير مخصّص للتشخيص الطبي",
        "safety_body": (
            "هذا التطبيق التفاعلي هو عرض تعليمي لتعلّم الآلة مبنيّ على قاعدة بيانات دراسة ويسكونسن التاريخية "
            "لأورام الثدي (Wisconsin Original). السمات الخلوية التسع (1–10) خاصة بتلك الدراسة البحثية ولا تتوفر "
            "عادةً في تقارير خزعة FNA السريرية الروتينية. النسب المئوية المعروضة هي تقديرات النموذج لهذا العرض فقط "
            "ولا يجوز الاعتماد عليها في أي قرار طبي."
        ),
        "lang_label": "اللغة",
        "sidebar_header": "حالات العرض والأمان",
        "model_label": "النموذج المعتمد",
        "presets_title": "حالات نموذجية من دراسة ويسكونسن",
        "reset_btn": "إعادة ضبط قيم العرض",
        "clear_toast": "تمت إعادة ضبط قيم العرض إلى القيمة الأساسية (1).",
        "security_note": (
            "الحماية مفعّلة: التحقق الرقمي SHA-256 للملفات، فحص صارم للمدخلات (1–10)، "
            "حماية XSRF، تعطيل التتبع وإخفاء تفاصيل أخطاء الخادم."
        ),
        "dataset_caption": (
            "بيانات ويسكونسن: {total} سجلًا لـ {unique_ids} معرف عينة فريد ({benign} حميدة، {malignant} خبيثة · "
            "القيم المفقودة في Bare Nuclei مُعوّضة من بيانات التدريب فقط)."
        ),
        "inputs_header": "السمات الخلوية لدراسة ويسكونسن (1 إلى 10)",
        "inputs_caption": "سمات مُقيّمة على عينات FNA في دراسة ويسكونسن (1 = مظهر طبيعي · 10 = شذوذ ملحوظ)",
        "summary_badge_abnormal": "{count} / 9 سمات مرتفعة (≥ 4)",
        "summary_badge_score": "المجموع التراكمي: {score} / 90",
        "group_architecture": "1. البنية الخلوية",
        "group_cohesion": "2. التماسك والسيتوبلازم",
        "group_nucleus": "3. النواة والانقسام الخلوي",
        "results_header": "تقدير النموذج للعرض التوضيحي (إرشادي)",
        "alert_high_title": "تقدير النموذج يميل نحو الخباثة (عرض توضيحي)",
        "alert_high_body": (
            "لهذه القيم المدخلة، يقدّر نموذج العرض تشابهًا قويًا مع الحالات الخبيثة في دراسة ويسكونسن. "
            "نتيجة تعليمية فقط ولا تصلح للاستخدام السريري."
        ),
        "alert_mod_title": "منطقة تقدير وسطية للنموذج (عرض توضيحي)",
        "alert_mod_body": (
            "تقع هذه القيم الافتراضية في نطاق وسطي ضمن بيانات ويسكونسن حيث ترتفع نسبة عدم اليقين. "
            "توضيح تعليمي فقط."
        ),
        "alert_low_title": "تقدير النموذج يميل نحو الحالة الحميدة (عرض توضيحي)",
        "alert_low_body": (
            "لهذه القيم المدخلة، يقدّر نموذج العرض تشابهًا مع الحالات الحميدة في دراسة ويسكونسن. "
            "نتيجة تعليمية فقط ولا تصلح للاستخدام السريري."
        ),
        "metric_class": "تقدير النموذج (الفئة)",
        "metric_mal": "تقدير النموذج: خبيث (عرض)",
        "metric_ben": "تقدير النموذج: حميد (عرض)",
        "class_malignant": "خبيث (4)",
        "class_benign": "حميد (2)",
        "gauge_name": "تقدير النموذج (عرض)",
        "gauge_alt": "مؤشر يعرض تقدير نموذج العرض بنسبة {prob:.1f} بالمئة",
        "confirm_export": (
            "أدرك أن هذا عرض تعليمي مبني على دراسة ويسكونسن البحثية "
            "(الدرجات 1–10 خاصة بالدراسة والتقديرات للعرض التعليمي فقط دون أي قيمة تشخيصية)."
        ),
        "download_btn": "تصدير ملخص العرض (.pdf)",
        "download_file": "oncoassist_demo_summary_ar.pdf",
        "prayer_heading": "الدعم المعنوي والدعاء بالشفاء",
        "quran_arabic": "وَإِذَا مَرِضْتُ فَهُوَ يَشْفِينِ",
        "quran_translation": "سورة الشعراء — الآية 80",
        "patient_prayer": "نسأل الله العظيم أن يعين المريض ويخفف عنه ويرزقه الشفاء العاجل والتام.",
        "explain_header": "تفسير التقدير ومقارنة دراسة ويسكونسن",
        "chart_title": "مساهمة السمات في تقدير النموذج",
        "chart_caption": "الأحمر (+) = يدفع التقدير نحو الخباثة · الأخضر (-) = يدفع نحو الحميدة",
        "chart_alt": "رسم بياني لمساهمة السمات الخلوية في تقدير النموذج",
        "chart_xaxis": "التأثير",
        "table_title": "المقارنة مع متوسطات دراسة ويسكونسن",
        "table_alt": "جدول مقارنة القيم المدخلة مع متوسط الحالات الحميدة والخبيثة في دراسة ويسكونسن",
        "col_criterion": "السمة",
        "col_impact": "التأثير",
        "col_patient": "العينة (من 10)",
        "col_benign_mean": "متوسط الحميد",
        "col_malignant_mean": "متوسط الخبيث",
        "col_status": "المستوى",
        "status_high": "مرتفع",
        "status_mod": "متوسط",
        "status_normal": "طبيعي",
        "expander_title": "التحقق الإحصائي الخالي من تسرب البيانات ({model})",
        "val_acc": "الدقة على الاختبار المجمّع ({n_test} حالة)",
        "val_recall": "الحساسية / Recall",
        "val_prec": "الدقة الإيجابية (الخبيث)",
        "val_cv": "التحقق المتقاطع المجمّع 5-Fold",
        "cm_title": "مصفوفة الالتباس (اختبار مجمّع حسب المعرّف · {n_test} حالة · 0 تداخل)",
        "cm_alt": "مصفوفة الالتباس على بيانات الاختبار المجمّعة حسب معرف العينة",
        "cm_row_ben": "الفعلي: حميد (2)",
        "cm_row_mal": "الفعلي: خبيث (4)",
        "cm_col_ben": "المتوقع: حميد (2)",
        "cm_col_mal": "المتوقع: خبيث (4)",
        "report_header": "ملخص عرض تعليمي لتعلّم الآلة — دراسة ويسكونسن (FNA)",
        "report_signoff": "مخرجات توضيحية تعليمية مبنية على سمات دراسة ويسكونسن البحثية — غير صالحة لأي استخدام طبي أو تشخيصي.",
    },
}

PRESET_LABELS: dict[str, dict[str, str]] = {
    "benign": {
        "fr": "Exemple profil bénin (démo)",
        "en": "Example benign profile (demo)",
        "ar": "مثال حالة حميدة (عرض)",
    },
    "borderline": {
        "fr": "Exemple profil limite (démo)",
        "en": "Example borderline profile (demo)",
        "ar": "مثال حالة حدّية (عرض)",
    },
    "malignant": {
        "fr": "Exemple profil malin (démo)",
        "en": "Example malignant profile (demo)",
        "ar": "مثال حالة خبيثة (عرض)",
    },
}


def t(lang: str, key: str, **kwargs: object) -> str:
    """Lookup localized string with optional format kwargs."""
    text = TRANSLATIONS.get(lang, TRANSLATIONS["en"])[key]
    return text.format(**kwargs) if kwargs else text
