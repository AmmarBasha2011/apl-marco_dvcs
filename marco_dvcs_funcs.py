"""مولّد تلقائياً — مكتبة marco_dvcs لـ APL.

مكتبة marco للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية marco، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARCO_DVCS_FUNCS = {
    "ماركو_توكين_اناليتيكس_ديستريبوتيون_جلب_ديستريبوتيون_شيفت": "marco.token_analytics.distribution.get_distribution_shift",
    "ماركو_توكين_اناليتيكس_ديستريبوتيون_جينيرات_ديستريبوتيون_ريبورت": "marco.token_analytics.distribution.generate_distribution_report",
    "ماركو_توكين_اناليتيكس_ديستريبوتيون_حمّل_توكين_فريكوينسيس": "marco.token_analytics.distribution.load_token_frequencies",
    "ماركو_توكين_اناليتيكس_ديستريبوتيون_ساف_توكين_فريكوينسيس": "marco.token_analytics.distribution.save_token_frequencies",
    "ماركو_توكين_اناليتيكس_ديستريبوتيون_كل_ديفيرجينك": "marco.token_analytics.distribution.kl_divergence",
    "ماركو_توكين_اناليتيكس_ديستريبوتيون_كومبوت_توكين_فريكوينسيس": "marco.token_analytics.distribution.compute_token_frequencies",
    "ماركو_جلب_بيانات": "marco.get_data",
    "ماركو_ريبرودوسيبيليتي_بروف_اوديت_سجل_ألحق_اوديت_ينتري": "marco.reproducibility_proof.audit_log.append_audit_entry",
    "ماركو_ريبرودوسيبيليتي_بروف_اوديت_سجل_اقرأ_اوديت_سجل": "marco.reproducibility_proof.audit_log.read_audit_log",
    "ماركو_ريبرودوسيبيليتي_بروف_كانونيكاليزير_إلى_كانونيكال_بايتات": "marco.reproducibility_proof.canonicalizer.to_canonical_bytes",
    "ماركو_ريبرودوسيبيليتي_بروف_كانونيكاليزير_ديتيكت_ستوتشاستيك_وبس": "marco.reproducibility_proof.canonicalizer.detect_stochastic_ops",
    "ماركو_ريبرودوسيبيليتي_بروف_كانونيكاليزير_فيريفي_ينتيجريتي": "marco.reproducibility_proof.canonicalizer.verify_integrity",
    "ماركو_ريبرودوسيبيليتي_بروف_كانونيكاليزير_كومبوت_داج_هاش": "marco.reproducibility_proof.canonicalizer.compute_dag_hash",
    "ماركو_ريبرودوسيبيليتي_بروف_كانونيكاليزير_كومبوت_كانونيكال_هاش": "marco.reproducibility_proof.canonicalizer.compute_canonical_hash",
    "ماركو_ريبرودوسيبيليتي_بروف_كانونيكاليزير_كومبوت_كريتور_سكريبت_هاش": "marco.reproducibility_proof.canonicalizer.compute_creator_script_hash",
    "ماركو_ساف_ريسولتس": "marco.save_results",
    "ماركو_كلي_مين_مين": "marco.cli.main.main",
    "ماركو_كلي_ويب_سيرف_API_ريكويست_هاندلير": "marco.cli.web_serve.APIRequestHandler",
    "ماركو_كلي_ويب_سيرف_API_ريكويست_هاندلير_دو_GET": "marco.cli.web_serve.APIRequestHandler.do_GET",
    "ماركو_كلي_ويب_سيرف_API_ريكويست_هاندلير_نهاية_هيديرس": "marco.cli.web_serve.APIRequestHandler.end_headers",
    "ماركو_كلي_ويب_سيرف_جلب_ريبو_ميتا": "marco.cli.web_serve.get_repo_meta",
    "ماركو_كلي_ويب_سيرف_جلب_كل_فيرسيونس": "marco.cli.web_serve.get_all_versions",
    "ماركو_كلي_ويب_سيرف_سيرف": "marco.cli.web_serve.serve",
    "ماركو_كلي_ينتيراكتيف_بويلد_ينتيراكتيف_إعداد": "marco.cli.interactive.build_interactive_config",
    "ماركو_كور_بريبروسيسور_احذف_ستوبوردس_نود": "marco.core.preprocessor.remove_stopwords_node",
    "ماركو_كور_بريبروسيسور_توبولوجيكال_رتّب_وردير": "marco.core.preprocessor.topological_sort_order",
    "ماركو_كور_بريبروسيسور_توكينيز_نود": "marco.core.preprocessor.tokenize_node",
    "ماركو_كور_بريبروسيسور_ديدوبليكات_نود": "marco.core.preprocessor.deduplicate_node",
    "ماركو_كور_بريبروسيسور_شغّل_بيبيلين_داج": "marco.core.preprocessor.run_pipeline_dag",
    "ماركو_كور_بريبروسيسور_صفّي_طول_نود": "marco.core.preprocessor.filter_length_node",
    "ماركو_كور_بريبروسيسور_عشوائي_عينة_نود": "marco.core.preprocessor.random_sample_node",
    "ماركو_كور_بريبروسيسور_فاليدات_داج": "marco.core.preprocessor.validate_dag",
    "ماركو_كور_بريبروسيسور_كانونيكال_بريبروسيسيد_بايتات_فروم_روس": "marco.core.preprocessor.canonical_preprocessed_bytes_from_rows",
    "ماركو_كور_بريبروسيسور_كومبوت_اوتبوت_هاش_فروم_روس": "marco.core.preprocessor.compute_output_hash_from_rows",
    "ماركو_كور_بريبروسيسور_كومبوت_ميتريكس_فور_روس": "marco.core.preprocessor.compute_metrics_for_rows",
    "ماركو_كور_بريبروسيسور_لويركاس_نود": "marco.core.preprocessor.lowercase_node",
    "ماركو_كور_بريبروسيسور_نورماليز_نيولينيس_نود": "marco.core.preprocessor.normalize_newlines_node",
    "ماركو_كور_بريبروسيسور_وبيركاس_كوستوم_نود": "marco.core.preprocessor.uppercase_custom_node",
    "ماركو_كور_ريبوسيتوري_إنشاء_فيرسيون": "marco.core.repository.create_version",
    "ماركو_كور_ريبوسيتوري_اتاتش_ريسولتس": "marco.core.repository.attach_results",
    "ماركو_كور_ريبوسيتوري_احذف_فيرسيون": "marco.core.repository.delete_version",
    "ماركو_كور_ريبوسيتوري_تاج_فيرسيون": "marco.core.repository.tag_version",
    "ماركو_كور_ريبوسيتوري_جلب_لينيج": "marco.core.repository.get_lineage",
    "ماركو_كور_ريبوسيتوري_ريستور_فيرسيون": "marco.core.repository.restore_version",
    "ماركو_كور_ريبوسيتوري_ريسولف_فيرسيون": "marco.core.repository.resolve_version",
    "ماركو_كور_ريبوسيتوري_قائمة_تاجس": "marco.core.repository.list_tags",
    "ماركو_كور_ريبوسيتوري_قائمة_فيرسيونس": "marco.core.repository.list_versions",
    "ماركو_كور_ريبوسيتوري_كانونيكال_جسون": "marco.core.repository.canonical_json",
    "ماركو_كور_ريبوسيتوري_كومبوت_راو_هاش": "marco.core.repository.compute_raw_hash",
    "ماركو_كور_ريبوسيتوري_يكسبورت_فيرسيون": "marco.core.repository.export_version",
    "ماركو_كور_ريبوسيتوري_يمبورت_فيرسيون": "marco.core.repository.import_version",
    "ماركو_كور_ريبوسيتوري_ينيت_ريبو": "marco.core.repository.init_repo",
    "ماركو_كور_كومباراتور_جينيرات_ديف_ريبورت": "marco.core.comparator.generate_diff_report",
    "ماركو_كور_كومباراتور_جينيرات_ماركدون_ريبورت": "marco.core.comparator.generate_markdown_report",
    "ماركو_كور_كومباراتور_حمّل_فوكاب_فروم_بريبروسيسيد": "marco.core.comparator.load_vocab_from_preprocessed",
    "ماركو_كور_كومباراتور_ديف_فيرسيونس_نص": "marco.core.comparator.diff_versions_text",
    "ماركو_كور_كومباراتور_كومبار_فيرسيونس": "marco.core.comparator.compare_versions",
    "ماركو_كور_لوكير_قفل_اكويسيتيون_خطأ": "marco.core.locker.LockAcquisitionError",
    "ماركو_كور_لوكير_ملف_قفل": "marco.core.locker.FileLock",
    "ماركو_كور_يفالوات_يفالوات_فيرسيون": "marco.core.evaluate.evaluate_version",
    "ماركو_موديل_دريفت_ديتيكت_داتاسيت_شيفت": "marco.model_drift.detect_dataset_shift",
    "ماركو_موديل_دريفت_شغّل_فول_دريفت_تشيك": "marco.model_drift.run_full_drift_check",
    "ماركو_موديل_دريفت_ينسوفيسينت_بيانات_خطأ": "marco.model_drift.InsufficientDataError",
    "ماركو_ويب_اب_ابي_فيرسيونس": "marco.web.app.api_versions",
    "ماركو_ويب_اب_فهرس": "marco.web.app.index",
    "ماركو_ويب_اب_فيرسيون_ديتيل": "marco.web.app.version_detail",
    "ماركو_ويب_اب_مين": "marco.web.app.main",
}

MARCO_DVCS_CONSTS = {
}

IMPORT_MODULES = ['marco', 'marco.cli.interactive', 'marco.cli.main', 'marco.cli.web_serve', 'marco.core.comparator', 'marco.core.evaluate', 'marco.core.locker', 'marco.core.preprocessor', 'marco.core.repository', 'marco.model_drift', 'marco.reproducibility_proof.audit_log', 'marco.reproducibility_proof.canonicalizer', 'marco.reproducibility_proof.verify', 'marco.token_analytics.distribution', 'marco.web.app']
IMPORT_CHECK = r"(?<![\w.])(?:marco)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARCO_DVCS_HELP = [
    "# marco_dvcs - مكتبة marco للغة APL",
]

_MARCO_DVCS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _marco_dvcs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARCO_DVCS_CONSTS:
        return MARCO_DVCS_CONSTS[word]
    if word in MARCO_DVCS_FUNCS:
        return MARCO_DVCS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARCO_DVCS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARCO_DVCS_TOKEN.sub(_marco_dvcs_replace, text)
