"""Internationalization (FR / EN / AR) strings for OncoAssist."""

from __future__ import annotations

TRANSLATIONS: dict[str, dict[str, str]] = {
    "fr": {
        "page_title": "OncoAssist — Aide au diagnostic cytologique",
        "title": "Aide au diagnostic cytologique",
        "subtitle": (
            "Saisissez les 9 scores microscopiques (échelle 1 à 10) issus de la biopsie FNA "
            "pour estimer la probabilité de malignité et visualiser les facteurs déterminants."
        ),
        "badge_medical": "Usage médical · Biopsie FNA",
        "badge_model": "Modèle déployé : {model}",
        "badge_security": "Intégrité vérifiée · SHA-256 ({sha})",
        "safety_title": "Aide à la réflexion médicale — Le modèle peut faire des erreurs",
        "safety_body": (
            "Ce modèle statistique (~97,1 % d'exactitude sur les tests) n'est pas infaillible : "
            "des faux positifs et des faux négatifs sont possibles. Utilisez ces probabilités pour "
            "nourrir votre réflexion clinique — ne lui confiez jamais le choix final, qui revient "
            "exclusivement au médecin."
        ),
        "lang_label": "Langue",
        "sidebar_header": "Dossiers & sécurité",
        "model_label": "Modèle déployé",
        "presets_title": "Cas types pour test rapide",
        "reset_btn": "Effacer le dossier (Confidentialité)",
        "clear_toast": "Données du patient effacées de la session.",
        "security_note": (
            "Sécurité active : vérification SHA-256 des artefacts, validation stricte (1–10), "
            "protection XSRF, télémétrie désactivée et masquage des traces serveur."
        ),
        "dataset_caption": (
            "Base validée : {total} biopsies ({benign} bénignes, {malignant} malignes · 0 valeur manquante)."
        ),
        "inputs_header": "Paramètres microscopiques (1 à 10)",
        "inputs_caption": "1 = aspect cellulaire normal · 10 = atypies marquées",
        "summary_badge_abnormal": "{count} / 9 critères élevés (≥ 4)",
        "summary_badge_score": "Score cumulé : {score} / 90",
        "group_architecture": "1. Architecture cellulaire",
        "group_cohesion": "2. Cohésion & cytoplasme",
        "group_nucleus": "3. Noyau & prolifération",
        "results_header": "Estimation probabiliste (indicative)",
        "alert_high_title": "Signal de suspicion élevée de malignité",
        "alert_high_body": (
            "Les scores saisis présentent de fortes atypies orientant vers une malignité. "
            "Ces résultats restent indicatifs : confirmation anatomopathologique requise par le médecin."
        ),
        "alert_mod_title": "Zone d'incertitude — Avis humain indispensable",
        "alert_mod_body": (
            "Profil cytologique intermédiaire où le modèle a une marge d'erreur plus élevée. "
            "Examen approfondi et jugement clinique du médecin indispensables."
        ),
        "alert_low_title": "Profil cytologique plutôt rassurant",
        "alert_low_body": (
            "Les scores orientent vers un profil bénin, sans exclure totalement une erreur du modèle. "
            "À croiser impérativement avec l'examen clinique et l'imagerie."
        ),
        "metric_class": "Tendance estimée",
        "metric_mal": "Probabilité maligne",
        "metric_ben": "Probabilité bénigne",
        "class_malignant": "Maligne (4)",
        "class_benign": "Bénigne (2)",
        "gauge_name": "Indice de risque",
        "gauge_alt": "Jauge de probabilité de malignité affichant {prob:.1f} pour cent",
        "confirm_export": (
            "Je confirme avoir vérifié les scores et compris que l'IA donne un avis indicatif "
            "susceptible d'erreurs (décision finale sous responsabilité médicale)."
        ),
        "download_btn": "Exporter le compte-rendu (.pdf)",
        "download_file": "rapport_aide_diagnostic.pdf",
        "prayer_heading": "Soutien spirituel & rétablissement",
        "quran_arabic": "وَإِذَا مَرِضْتُ فَهُوَ يَشْفِينِ",
        "quran_translation": "« Et quand je suis malade, c'est Lui qui me guérit. » — Coran, Sourate Ash-Shu'ara (26:80)",
        "patient_prayer": "Qu'Allah vienne en aide au patient, lui accorde force, sérénité et un prompt rétablissement.",
        "explain_header": "Explicabilité & référence clinique",
        "chart_title": "Facteurs orientant la prédiction",
        "chart_caption": "Rouge (+) = oriente vers la malignité · Vert (-) = oriente vers la bénignité",
        "chart_alt": "Graphique en barres des facteurs orientant vers bénigne ou maligne",
        "chart_xaxis": "Impact",
        "table_title": "Comparaison aux dossiers de référence",
        "table_alt": "Tableau comparatif des 9 scores du patient par rapport aux moyennes bénignes et malignes",
        "col_criterion": "Critère",
        "col_impact": "Impact",
        "col_patient": "Note patient (/10)",
        "col_benign_mean": "Moy. bénins",
        "col_malignant_mean": "Moy. malins",
        "col_status": "Statut",
        "status_high": "Élevé",
        "status_mod": "Modéré",
        "status_normal": "Normal",
        "expander_title": "Validation statistique du modèle déployé ({model})",
        "val_acc": "Exactitude (139 cas test)",
        "val_recall": "Sensibilité / Recall",
        "val_prec": "Précision (Maligne)",
        "val_cv": "Score CV 5-Fold",
        "cm_title": "Matrice de confusion (jeu de test · 139 cas)",
        "cm_alt": "Matrice de confusion sur le jeu de test",
        "cm_row_ben": "Réel : Bénigne (2)",
        "cm_row_mal": "Réel : Maligne (4)",
        "cm_col_ben": "Prédit : Bénigne (2)",
        "cm_col_mal": "Prédit : Maligne (4)",
        "report_header": "NOTE INDICATIVE D'AIDE À LA RÉFLEXION MÉDICALE (FNA)",
        "report_signoff": "Document interne d'aide à la réflexion destiné uniquement à la lecture du médecin — ne pas remettre tel quel comme diagnostic.",
    },
    "en": {
        "page_title": "OncoAssist — Cytology Decision Support",
        "title": "Cytology diagnostic assistant",
        "subtitle": (
            "Enter the 9 microscopic scores (1 to 10 scale) from the FNA biopsy report "
            "to estimate malignancy probability and inspect key cellular drivers."
        ),
        "badge_medical": "Clinical Use · FNA Biopsy",
        "badge_model": "Deployed model: {model}",
        "badge_security": "Integrity verified · SHA-256 ({sha})",
        "safety_title": "Decision support only — The model can make mistakes",
        "safety_body": (
            "This statistical model (~97.1% test accuracy) is not infallible: false positives "
            "and false negatives can still occur. Use these probabilities for insights to guide "
            "your analysis — never give the final decision to the AI, which belongs exclusively to the doctor."
        ),
        "lang_label": "Language",
        "sidebar_header": "Presets & security",
        "model_label": "Deployed model",
        "presets_title": "Quick test clinical presets",
        "reset_btn": "Clear patient data (Privacy)",
        "clear_toast": "Patient scores cleared from session.",
        "security_note": (
            "Security controls active: SHA-256 artifact check, strict 1–10 validation, "
            "XSRF protection, telemetry disabled, and server trace redaction."
        ),
        "dataset_caption": (
            "Validated cohort: {total} biopsies ({benign} benign, {malignant} malignant · 0 missing values)."
        ),
        "inputs_header": "Microscopic criteria (1 to 10)",
        "inputs_caption": "1 = normal cellular appearance · 10 = marked atypia",
        "summary_badge_abnormal": "{count} / 9 elevated criteria (≥ 4)",
        "summary_badge_score": "Total atypia score: {score} / 90",
        "group_architecture": "1. Cellular architecture",
        "group_cohesion": "2. Cohesion & cytoplasm",
        "group_nucleus": "3. Nucleus & proliferation",
        "results_header": "Probabilistic assessment (advisory)",
        "alert_high_title": "High-risk signal for malignancy",
        "alert_high_body": (
            "Entered scores show strong cellular atypia aligned with malignancy. "
            "Advisory signal only: physician confirmation and pathology review required."
        ),
        "alert_mod_title": "Uncertain zone — Physician review essential",
        "alert_mod_body": (
            "Intermediate cytological profile where model error risk is higher. "
            "Further workup and independent clinical judgment required."
        ),
        "alert_low_title": "Reassuring cytological profile",
        "alert_low_body": (
            "Entered scores align predominantly with a benign profile, though model errors remain possible. "
            "Always correlate with clinical examination and imaging."
        ),
        "metric_class": "Estimated tendency",
        "metric_mal": "Malignant probability",
        "metric_ben": "Benign probability",
        "class_malignant": "Malignant (4)",
        "class_benign": "Benign (2)",
        "gauge_name": "Risk index",
        "gauge_alt": "Malignancy probability gauge showing {prob:.1f} percent",
        "confirm_export": (
            "I confirm I reviewed the scores and understand the AI gives advisory insights only "
            "and can make mistakes (final medical decision rests with the doctor)."
        ),
        "download_btn": "Export advisory report (.pdf)",
        "download_file": "cytology_advisory_report.pdf",
        "prayer_heading": "Compassion & Healing Prayer",
        "quran_arabic": "وَإِذَا مَرِضْتُ فَهُوَ يَشْفِينِ",
        "quran_translation": "\"And when I am ill, it is He who cures me.\" — Qur'an, Surah Ash-Shu'ara (26:80)",
        "patient_prayer": "May God help the patient, ease their burden, and grant them a swift and complete recovery.",
        "explain_header": "Explainability & reference cohort",
        "chart_title": "Drivers behind this prediction",
        "chart_caption": "Red (+) = pushes toward malignant · Green (-) = pushes toward benign",
        "chart_alt": "Bar chart of cytological drivers toward benign or malignant",
        "chart_xaxis": "Impact",
        "table_title": "Comparison with reference cohort",
        "table_alt": "Comparison table of patient scores against benign and malignant averages",
        "col_criterion": "Criterion",
        "col_impact": "Impact",
        "col_patient": "Patient (/10)",
        "col_benign_mean": "Benign avg",
        "col_malignant_mean": "Malignant avg",
        "col_status": "Status",
        "status_high": "High",
        "status_mod": "Moderate",
        "status_normal": "Normal",
        "expander_title": "Validation metrics for deployed model ({model})",
        "val_acc": "Accuracy (139 test cases)",
        "val_recall": "Sensitivity / Recall",
        "val_prec": "Precision (Malignant)",
        "val_cv": "5-Fold CV score",
        "cm_title": "Confusion matrix (holdout test set · 139 cases)",
        "cm_alt": "Confusion matrix on test set",
        "cm_row_ben": "Actual: Benign (2)",
        "cm_row_mal": "Actual: Malignant (4)",
        "cm_col_ben": "Pred: Benign (2)",
        "cm_col_mal": "Pred: Malignant (4)",
        "report_header": "ADVISORY CYTOLOGY DECISION-SUPPORT NOTE (FNA)",
        "report_signoff": "Internal advisory summary for physician review only — not an official signed clinical diagnosis.",
    },
    "ar": {
        "page_title": "OncoAssist — مساعد التشخيص الخلوي الطبي",
        "title": "مساعد التشخيص الخلوي الطبي",
        "subtitle": (
            "أدخل الدرجات المجهرية التسع (من 1 إلى 10) الناتجة عن فحص الخزعة (FNA) "
            "لتقدير احتمال الورم الخبيث ومعاينة العوامل المؤثرة."
        ),
        "badge_medical": "استخدام طبي · خزعة FNA",
        "badge_model": "النموذج المعتمد: {model}",
        "badge_security": "سلامة الملفات مؤكدة · SHA-256 ({sha})",
        "safety_title": "أداة مساعدة على التفكير الطبي — النموذج قد يخطئ",
        "safety_body": (
            "هذا النموذج الإحصائي (بدقة اختبار ~97.1%) ليس معصومًا من الخطأ، فقد يقع في "
            "نتائج إيجابية أو سلبية خاطئة. استعمل هذه الاحتمالات للاستئناس بها في تحليلك الطبي "
            "— ولا تمنح القرار النهائي للذكاء الاصطناعي أبدًا، فالقرار الأخير يعود للطبيب حصرًا."
        ),
        "lang_label": "اللغة",
        "sidebar_header": "حالات سريعة والأمان",
        "model_label": "النموذج المعتمد",
        "presets_title": "حالات نموذجية للاختبار السريع",
        "reset_btn": "مسح بيانات المريض (الخصوصية)",
        "clear_toast": "تم مسح بيانات المريض من الجلسة بنجاح.",
        "security_note": (
            "الحماية مفعّلة: التحقق الرقمي SHA-256 للملفات، فحص صارم للمدخلات (1–10)، "
            "حماية XSRF، تعطيل التتبع وإخفاء تفاصيل أخطاء الخادم."
        ),
        "dataset_caption": (
            "قاعدة البيانات المرجعية: {total} خزعة معتمدة ({benign} حميدة، {malignant} خبيثة · 0 قيم مفقودة)."
        ),
        "inputs_header": "المعايير المجهرية (من 1 إلى 10)",
        "inputs_caption": "1 = مظهر خلوي طبيعي · 10 = شذوذ خلوي ملحوظ",
        "summary_badge_abnormal": "{count} / 9 معايير مرتفعة (≥ 4)",
        "summary_badge_score": "المجموع التراكمي: {score} / 90",
        "group_architecture": "1. البنية الخلوية",
        "group_cohesion": "2. التماسك والسيتوبلازم",
        "group_nucleus": "3. النواة والانقسام الخلوي",
        "results_header": "التقدير الاحتمالي (استرشادي فقط)",
        "alert_high_title": "مؤشر اشتباه مرتفع بالخباثة",
        "alert_high_body": (
            "تُظهر القيم المدخلة شذوذًا خلويًا قويًا يميل نحو الورم الخبيث. "
            "تبقى هذه النتيجة استرشادية فقط وتتطلب تأكيدًا تشريحيًا مرضيًا من الطبيب."
        ),
        "alert_mod_title": "منطقة غير حاسمة — رأي الطبيب ضروري",
        "alert_mod_body": (
            "ملف خلوي وسطي ترتفع فيه احتمالية خطأ النموذج. "
            "يُوصى بفحوصات إضافية وتقييم سريري مستقل من الطبيب."
        ),
        "alert_low_title": "ملف خلوي مطمئن إجمالًا",
        "alert_low_body": (
            "تميل القيم المدخلة إلى حالة حميدة، دون استبعاد احتمال خطأ النموذج كليًا. "
            "يجب دائمًا ربطها بالفحص السريري والتصوير الطبي."
        ),
        "metric_class": "التوجّه المقدّر",
        "metric_mal": "احتمال الورم الخبيث",
        "metric_ben": "احتمال الورم الحميد",
        "class_malignant": "خبيث (4)",
        "class_benign": "حميد (2)",
        "gauge_name": "مؤشر الخطورة",
        "gauge_alt": "مؤشر احتمال الورم الخبيث بنسبة {prob:.1f} بالمئة",
        "confirm_export": (
            "أؤكد أنني راجعت القيم وأدرك أن هذا التقرير استرشادي وقد يخطئ "
            "(القرار الطبي النهائي يخص الطبيب فقط)."
        ),
        "download_btn": "تصدير التقرير الاسترشادي (.pdf)",
        "download_file": "cytology_report_ar.pdf",
        "prayer_heading": "الدعم المعنوي والدعاء بالشفاء",
        "quran_arabic": "وَإِذَا مَرِضْتُ فَهُوَ يَشْفِينِ",
        "quran_translation": "سورة الشعراء — الآية 80",
        "patient_prayer": "نسأل الله العظيم أن يعين المريض ويخفف عنه ويرزقه الشفاء العاجل والتام.",
        "explain_header": "تفسير النتيجة والمقارنة المرجعية",
        "chart_title": "العوامل الموجّهة لهذا التقدير",
        "chart_caption": "الأحمر (+) = يدفع نحو الخباثة · الأخضر (-) = يدفع نحو الحميدة",
        "chart_alt": "رسم بياني للعوامل المؤثرة في التقدير",
        "chart_xaxis": "التأثير",
        "table_title": "المقارنة مع الحالات المرجعية",
        "table_alt": "جدول مقارنة قيم المريض مع متوسط الحالات الحميدة والخبيثة",
        "col_criterion": "المعيار",
        "col_impact": "التأثير",
        "col_patient": "قيمة المريض (من 10)",
        "col_benign_mean": "متوسط الحميد",
        "col_malignant_mean": "متوسط الخبيث",
        "col_status": "الحالة",
        "status_high": "مرتفع",
        "status_mod": "متوسط",
        "status_normal": "طبيعي",
        "expander_title": "التحقق الإحصائي للنموذج المعتمد ({model})",
        "val_acc": "الدقة على الاختبار (139 حالة)",
        "val_recall": "الحساسية / Recall",
        "val_prec": "الدقة الإيجابية (الخبيث)",
        "val_cv": "التحقق المتقاطع 5-Fold",
        "cm_title": "مصفوفة الالتباس (مجموعة الاختبار · 139 حالة)",
        "cm_alt": "مصفوفة الالتباس على بيانات الاختبار",
        "cm_row_ben": "الفعلي: حميد (2)",
        "cm_row_mal": "الفعلي: خبيث (4)",
        "cm_col_ben": "المتوقع: حميد (2)",
        "cm_col_mal": "المتوقع: خبيث (4)",
        "report_header": "مذكرة استرشادية للمساعدة على التشخيص الخلوي (FNA)",
        "report_signoff": "ملخص داخلي للمساعدة على القراءة مخصّص للطبيب فقط — لا يُعتمد كوثيقة تشخيص نهائي.",
    },
}

PRESET_LABELS: dict[str, dict[str, str]] = {
    "benign": {
        "fr": "Cas rassurant (bénin)",
        "en": "Reassuring case (benign)",
        "ar": "حالة مطمئنة (حميدة)",
    },
    "borderline": {
        "fr": "Cas limite (à surveiller)",
        "en": "Borderline case (monitor)",
        "ar": "حالة حدّية (للمراقبة)",
    },
    "malignant": {
        "fr": "Cas suspect (malin)",
        "en": "Suspect case (malignant)",
        "ar": "حالة مشتبه بها (خبيثة)",
    },
}


def t(lang: str, key: str, **kwargs: object) -> str:
    """Lookup localized string with optional format kwargs."""
    text = TRANSLATIONS.get(lang, TRANSLATIONS["fr"])[key]
    return text.format(**kwargs) if kwargs else text
