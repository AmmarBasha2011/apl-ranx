"""مولّد تلقائياً — مكتبة ranx لـ APL.

مكتبة ranx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ranx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RANX_FUNCS = {
    "رانكس_بيانات_ستروكتوريس_ريبورت_ريبورت": "ranx.data_structures.report.Report",
    "رانكس_بيانات_ستروكتوريس_ريبورت_ريبورت_إلى_تابل": "ranx.data_structures.report.Report.to_table",
    "رانكس_بيانات_ستروكتوريس_ريبورت_ريبورت_إلى_داتافرام": "ranx.data_structures.report.Report.to_dataframe",
    "رانكس_بيانات_ستروكتوريس_ريبورت_ريبورت_إلى_قاموس": "ranx.data_structures.report.Report.to_dict",
    "رانكس_بيانات_ستروكتوريس_ريبورت_ريبورت_إلى_لاتيكس": "ranx.data_structures.report.Report.to_latex",
    "رانكس_بيانات_ستروكتوريس_ريبورت_ريبورت_برينت_ريسولتس": "ranx.data_structures.report.Report.print_results",
    "رانكس_بيانات_ستروكتوريس_ريبورت_ريبورت_جلب_حالة_تيست_لابيل": "ranx.data_structures.report.Report.get_stat_test_label",
    "رانكس_بيانات_ستروكتوريس_ريبورت_ريبورت_جلب_سوبيرسكريبت_فور_تابل": "ranx.data_structures.report.Report.get_superscript_for_table",
    "رانكس_بيانات_ستروكتوريس_ريبورت_ريبورت_جلب_سوبيرسكريبت_فور_لاتيكس": "ranx.data_structures.report.Report.get_superscript_for_latex",
    "رانكس_بيانات_ستروكتوريس_ريبورت_ريبورت_جلب_فانتومس_فور_لاتيكس": "ranx.data_structures.report.Report.get_phantoms_for_latex",
    "رانكس_بيانات_ستروكتوريس_ريبورت_ريبورت_جلب_متري_لابيل": "ranx.data_structures.report.Report.get_metric_label",
    "رانكس_بيانات_ستروكتوريس_ريبورت_ريبورت_ساف": "ranx.data_structures.report.Report.save",
    "رانكس_بيانات_ستروكتوريس_ريبورت_ريبورت_فورمات_سكور": "ranx.data_structures.report.Report.format_score",
    "رانكس_بيانات_ستروكتوريس_شغّل_جلب_ملف_كيند": "ranx.data_structures.run.get_file_kind",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل": "ranx.data_structures.run.Run",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_أضف": "ranx.data_structures.run.Run.add",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_أضف_سكور": "ranx.data_structures.run.Run.add_score",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_أضف_مولتي": "ranx.data_structures.run.Run.add_multi",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_إلى_تيبيد_قائمة": "ranx.data_structures.run.Run.to_typed_list",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_إلى_داتافرام": "ranx.data_structures.run.Run.to_dataframe",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_إلى_قاموس": "ranx.data_structures.run.Run.to_dict",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_جلب_دوك_يدس_اند_سكوريس": "ranx.data_structures.run.Run.get_doc_ids_and_scores",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_جلب_كويري_يدس": "ranx.data_structures.run.Run.get_query_ids",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_رتّب": "ranx.data_structures.run.Run.sort",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_ساف": "ranx.data_structures.run.Run.save",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_فروم_باركويت": "ranx.data_structures.run.Run.from_parquet",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_فروم_دف": "ranx.data_structures.run.Run.from_df",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_فروم_رانكسهوب": "ranx.data_structures.run.Run.from_ranxhub",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_فروم_قاموس": "ranx.data_structures.run.Run.from_dict",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_فروم_ملف": "ranx.data_structures.run.Run.from_file",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_ماك_كومبارابل": "ranx.data_structures.run.Run.make_comparable",
    "رانكس_بيانات_ستروكتوريس_شغّل_شغّل_مفاتيح": "ranx.data_structures.run.Run.keys",
    "رانكس_بيانات_ستروكتوريس_فروزينسيت_قاموس_فروزينسيت_قاموس": "ranx.data_structures.frozenset_dict.FrozensetDict",
    "رانكس_بيانات_ستروكتوريس_قريلس_جلب_ملف_كيند": "ranx.data_structures.qrels.get_file_kind",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس": "ranx.data_structures.qrels.Qrels",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_أضف": "ranx.data_structures.qrels.Qrels.add",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_أضف_سكور": "ranx.data_structures.qrels.Qrels.add_score",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_أضف_مولتي": "ranx.data_structures.qrels.Qrels.add_multi",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_إلى_تيبيد_قائمة": "ranx.data_structures.qrels.Qrels.to_typed_list",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_إلى_داتافرام": "ranx.data_structures.qrels.Qrels.to_dataframe",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_إلى_قاموس": "ranx.data_structures.qrels.Qrels.to_dict",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_جلب_دوك_يدس_اند_سكوريس": "ranx.data_structures.qrels.Qrels.get_doc_ids_and_scores",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_جلب_كويري_يدس": "ranx.data_structures.qrels.Qrels.get_query_ids",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_رتّب": "ranx.data_structures.qrels.Qrels.sort",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_ساف": "ranx.data_structures.qrels.Qrels.save",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_ضبط_ريليفانك_ليفيل": "ranx.data_structures.qrels.Qrels.set_relevance_level",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_فروم_باركويت": "ranx.data_structures.qrels.Qrels.from_parquet",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_فروم_دف": "ranx.data_structures.qrels.Qrels.from_df",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_فروم_قاموس": "ranx.data_structures.qrels.Qrels.from_dict",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_فروم_ملف": "ranx.data_structures.qrels.Qrels.from_file",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_فروم_ير_داتاسيتس": "ranx.data_structures.qrels.Qrels.from_ir_datasets",
    "رانكس_بيانات_ستروكتوريس_قريلس_قريلس_مفاتيح": "ranx.data_structures.qrels.Qrels.keys",
    "رانكس_بيانات_ستروكتوريس_وبتيميزاتيون_ريبورت_وبتيميزاتيون_ريبورت": "ranx.data_structures.optimization_report.OptimizationReport",
    "رانكس_بيانات_ستروكتوريس_وبتيميزاتيون_ريبورت_وبتيميزاتيون_ريبورت_إلى_تابل": "ranx.data_structures.optimization_report.OptimizationReport.to_table",
    "رانكس_بيانات_ستروكتوريس_وبتيميزاتيون_ريبورت_وبتيميزاتيون_ريبورت_جلب_متري_لابيل": "ranx.data_structures.optimization_report.OptimizationReport.get_metric_label",
    "رانكس_بيانات_ستروكتوريس_وبتيميزاتيون_ريبورت_وبتيميزاتيون_ريبورت_ستيل_بيست": "ranx.data_structures.optimization_report.OptimizationReport.style_best",
    "رانكس_بيانات_ستروكتوريس_وبتيميزاتيون_ريبورت_وبتيميزاتيون_ريبورت_فورمات_سكور": "ranx.data_structures.optimization_report.OptimizationReport.format_score",
    "رانكس_دونلودير_دونلود_ملف": "ranx.downloader.download_file",
    "رانكس_دونلودير_دونلودير": "ranx.downloader.downloader",
    "رانكس_رانكسهوب_جلب_متري_لابيل": "ranx.ranxhub.get_metric_label",
    "رانكس_رانكسهوب_ساف": "ranx.ranxhub.save",
    "رانكس_ستاتيستيكال_تيستس_كومبوت_ستاتيستيكال_سيجنيفيكانك": "ranx.statistical_tests.compute_statistical_significance",
    "رانكس_فوسيون_فوسيون_سويتش": "ranx.fusion.fusion_switch",
    "رانكس_فوسيون_كومون_يستيمات_بروبس": "ranx.fusion.common.estimate_probs",
    "رانكس_فوسيون_كومون_يستيمات_بروبس_مولتي": "ranx.fusion.common.estimate_probs_multi",
    "رانكس_فوسيون_وبتيميزاتيون_وبتيميز_ويغتس_جلب_بوسيبل_ويغتس": "ranx.fusion_optimization.optimize_weights.get_possible_weights",
    "رانكس_فوسيون_وبتيميزاتيون_وبتيميز_ويغتس_جلب_تريال_كونفيجس": "ranx.fusion_optimization.optimize_weights.get_trial_configs",
    "رانكس_فوسيون_وبتيميزاتيون_وبتيميز_ويغتس_وبتيميز_ويغتس": "ranx.fusion_optimization.optimize_weights.optimize_weights",
    "رانكس_فوسيون_وبتيميزاتيون_وبتيميزاتيون_سويتش": "ranx.fusion_optimization.optimization_switch",
    "رانكس_فوسيون_وبتيميزاتيون_يملك_هيبيربارامس": "ranx.fusion_optimization.has_hyperparams",
    "رانكس_ميتريكس_جلب_نون_ريل_ليستس_جلب_نون_ريل_ليستس": "ranx.metrics.get_non_rel_lists.get_non_rel_lists",
    "رانكس_ميتريكس_جلب_ونجودجيد_ليستس_جلب_ونجودجيد_ليستس": "ranx.metrics.get_unjudged_lists.get_unjudged_lists",
    "رانكس_ميتريكس_متري_سويتش": "ranx.metrics.metric_switch",
    "رانكس_نورماليزاتيون_نورم_سويتش": "ranx.normalization.norm_switch",
    "رانكس_وتيلس_بيثون_قاموس_إلى_تيبيد_قائمة": "ranx.utils.python_dict_to_typed_list",
    "رانكس_وتيلس_داتافرام_إلى_قاموس": "ranx.utils.dataframe_to_dict",
    "رانكس_وتيلس_شغّل_ملف_إلى_قاموس": "ranx.utils.run_file_to_dict",
    "رانكس_وتيلس_قريلس_ملف_إلى_قاموس": "ranx.utils.qrels_file_to_dict",
    "رانكس_يو_تمب_مسار": "ranx.io.tmp_path",
    "رانكس_يو_جلب_تمب_مسار": "ranx.io.get_tmp_path",
    "رانكس_يو_جلب_مسار": "ranx.io.get_path",
    "رانكس_يو_جلب_ورل": "ranx.io.get_url",
    "رانكس_يو_حمّل_جسون": "ranx.io.load_json",
    "رانكس_يو_حمّل_لز_4": "ranx.io.load_lz4",
    "رانكس_يو_دونلود": "ranx.io.download",
    "رانكس_يو_ساف_جسون": "ranx.io.save_json",
    "رانكس_يو_ساف_لز_4": "ranx.io.save_lz4",
    "رانكس_يو_هوم_مسار": "ranx.io.home_path",
}

RANX_CONSTS = {
}

IMPORT_MODULES = ['ranx', 'ranx.data_structures.frozenset_dict', 'ranx.data_structures.optimization_report', 'ranx.data_structures.qrels', 'ranx.data_structures.report', 'ranx.data_structures.run', 'ranx.downloader', 'ranx.fusion', 'ranx.fusion.bayesfuse', 'ranx.fusion.bordafuse', 'ranx.fusion.comb_anz', 'ranx.fusion.comb_gmnz', 'ranx.fusion.comb_max', 'ranx.fusion.comb_med', 'ranx.fusion.comb_min', 'ranx.fusion.comb_mnz', 'ranx.fusion.comb_sum', 'ranx.fusion.common', 'ranx.fusion.condorcet', 'ranx.fusion.isr', 'ranx.fusion.log_isr', 'ranx.fusion.logn_isr', 'ranx.fusion.mapfuse', 'ranx.fusion.mixed', 'ranx.fusion.posfuse', 'ranx.fusion.probfuse', 'ranx.fusion.rbc', 'ranx.fusion.rrf', 'ranx.fusion.segfuse', 'ranx.fusion.slidefuse', 'ranx.fusion.weighted_bordafuse', 'ranx.fusion.weighted_condorcet', 'ranx.fusion.wmnz', 'ranx.fusion.wsum', 'ranx.fusion_optimization', 'ranx.fusion_optimization.optimize_bayesfuse', 'ranx.fusion_optimization.optimize_comb_gmnz', 'ranx.fusion_optimization.optimize_logn_isr', 'ranx.fusion_optimization.optimize_mapfuse', 'ranx.fusion_optimization.optimize_mixed', 'ranx.fusion_optimization.optimize_posfuse', 'ranx.fusion_optimization.optimize_probfuse', 'ranx.fusion_optimization.optimize_rbc', 'ranx.fusion_optimization.optimize_rrf', 'ranx.fusion_optimization.optimize_segfuse', 'ranx.fusion_optimization.optimize_slidefuse', 'ranx.fusion_optimization.optimize_weighted_bordafuse', 'ranx.fusion_optimization.optimize_weighted_condorcet', 'ranx.fusion_optimization.optimize_weights', 'ranx.fusion_optimization.optimize_wmnz', 'ranx.fusion_optimization.optimize_wsum', 'ranx.io', 'ranx.meta.compare', 'ranx.meta.evaluate', 'ranx.meta.fuse', 'ranx.meta.normalize', 'ranx.meta.optimize_fusion', 'ranx.meta.plot', 'ranx.metrics', 'ranx.metrics.average_precision', 'ranx.metrics.bpref', 'ranx.metrics.f1', 'ranx.metrics.get_hit_lists', 'ranx.metrics.get_non_rel_lists', 'ranx.metrics.get_unjudged_lists', 'ranx.metrics.hit_rate', 'ranx.metrics.hits', 'ranx.metrics.interpolated_precision_at_recall', 'ranx.metrics.ndcg', 'ranx.metrics.precision', 'ranx.metrics.r_precision', 'ranx.metrics.rank_biased_precision', 'ranx.metrics.recall', 'ranx.metrics.reciprocal_rank', 'ranx.normalization', 'ranx.normalization.borda_norm', 'ranx.normalization.max_norm', 'ranx.normalization.min_max_norm', 'ranx.normalization.rank_norm', 'ranx.normalization.sum_norm', 'ranx.normalization.zmuv_norm', 'ranx.ranxhub', 'ranx.statistical_tests', 'ranx.statistical_tests.paired_student_t_test', 'ranx.statistical_tests.tukey_hsd_test', 'ranx.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ranx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RANX_HELP = [
    "# ranx - مكتبة ranx للغة APL",
]

_RANX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ranx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RANX_CONSTS:
        return RANX_CONSTS[word]
    if word in RANX_FUNCS:
        return RANX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RANX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RANX_TOKEN.sub(_ranx_replace, text)
