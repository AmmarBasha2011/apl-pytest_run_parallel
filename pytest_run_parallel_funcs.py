"""مولّد تلقائياً — مكتبة pytest_run_parallel لـ APL.

مكتبة pytest_run_parallel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_run_parallel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_RUN_PARALLEL_FUNCS = {
    "بيتيست_شغّل_باراليل_بلوجين_بيتيست_ادوبتيون": "pytest_run_parallel.plugin.pytest_addoption",
    "بيتيست_شغّل_باراليل_بلوجين_بيتيست_كونفيجور": "pytest_run_parallel.plugin.pytest_configure",
    "بيتيست_شغّل_باراليل_بلوجين_ثريد_فهرس": "pytest_run_parallel.plugin.thread_index",
    "بيتيست_شغّل_باراليل_بلوجين_ثريد_كومب": "pytest_run_parallel.plugin.thread_comp",
    "بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين": "pytest_run_parallel.plugin.RunParallelPlugin",
    "بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين_بيتيست_تيرمينال_سوماري": "pytest_run_parallel.plugin.RunParallelPlugin.pytest_terminal_summary",
    "بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين_بيتيست_رونتيستلوب": "pytest_run_parallel.plugin.RunParallelPlugin.pytest_runtestloop",
    "بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين_بيتيست_ريبورت_تيستستاتوس": "pytest_run_parallel.plugin.RunParallelPlugin.pytest_report_teststatus",
    "بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين_بيتيست_ريبورت_كوليكتيونفينيش": "pytest_run_parallel.plugin.RunParallelPlugin.pytest_report_collectionfinish",
    "بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين_بيتيست_كوليكتيون_فينيش": "pytest_run_parallel.plugin.RunParallelPlugin.pytest_collection_finish",
    "بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين_بيتيست_وارنينج_ريكورديد": "pytest_run_parallel.plugin.RunParallelPlugin.pytest_warning_recorded",
    "بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين_سكيبيد_ور_نوت_باراليل": "pytest_run_parallel.plugin.RunParallelPlugin.skipped_or_not_parallel",
    "بيتيست_شغّل_باراليل_بلوجين_نوم_باراليل_ثريدس": "pytest_run_parallel.plugin.num_parallel_threads",
    "بيتيست_شغّل_باراليل_بلوجين_نوم_يتيراتيونس": "pytest_run_parallel.plugin.num_iterations",
    "بيتيست_شغّل_باراليل_بلوجين_وراب_فونكتيون_باراليل": "pytest_run_parallel.plugin.wrap_function_parallel",
    "بيتيست_شغّل_باراليل_بلوجين_يتيراتيون_فهرس": "pytest_run_parallel.plugin.iteration_index",
    "بيتيست_شغّل_باراليل_ثريد_كومباراتور_ثريد_كومباراتور": "pytest_run_parallel.thread_comparator.ThreadComparator",
    "بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_ثريد_ونساف_نود_فيسيتور": "pytest_run_parallel.thread_unsafe_detection.ThreadUnsafeNodeVisitor",
    "بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_ثريد_ونساف_نود_فيسيتور_فيسيت": "pytest_run_parallel.thread_unsafe_detection.ThreadUnsafeNodeVisitor.visit",
    "بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_ثريد_ونساف_نود_فيسيتور_فيسيت_استدعاء": "pytest_run_parallel.thread_unsafe_detection.ThreadUnsafeNodeVisitor.visit_Call",
    "بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_ثريد_ونساف_نود_فيسيتور_فيسيت_اسيجن": "pytest_run_parallel.thread_unsafe_detection.ThreadUnsafeNodeVisitor.visit_Assign",
    "بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_كونستروكت_أساس_بلوكليست": "pytest_run_parallel.thread_unsafe_detection.construct_base_blocklist",
    "بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_كونستروكت_ثريد_ونساف_فيكستوريس": "pytest_run_parallel.thread_unsafe_detection.construct_thread_unsafe_fixtures",
    "بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_هل_هيبوثيسيس_تيست": "pytest_run_parallel.thread_unsafe_detection.is_hypothesis_test",
    "بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_يدينتيفي_ثريد_ونساف_نوديس": "pytest_run_parallel.thread_unsafe_detection.identify_thread_unsafe_nodes",
    "بيتيست_شغّل_باراليل_كبو_ديتيكتيون_جلب_لوجيكال_كبوس": "pytest_run_parallel.cpu_detection.get_logical_cpus",
    "بيتيست_شغّل_باراليل_وتيلس_اوتو_ور_صحيح": "pytest_run_parallel.utils.auto_or_int",
    "بيتيست_شغّل_باراليل_وتيلس_جلب_كونفيجوريد_نوم_وركيرس": "pytest_run_parallel.utils.get_configured_num_workers",
    "بيتيست_شغّل_باراليل_وتيلس_جلب_نوم_وركيرس": "pytest_run_parallel.utils.get_num_workers",
    "بيتيست_شغّل_باراليل_وتيلس_جلب_نوم_يتيراتيونس": "pytest_run_parallel.utils.get_num_iterations",
}

PYTEST_RUN_PARALLEL_CONSTS = {
    "بيتيست_شغّل_باراليل_بلوجين_GIL_ينابليد_ERROR_TEXT": "pytest_run_parallel.plugin.GIL_ENABLED_ERROR_TEXT",
    "بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_كتيبيس_IS_ثريدساف": "pytest_run_parallel.thread_unsafe_detection.CTYPES_IS_THREADSAFE",
    "بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_وارنينجس_IS_ثريدساف": "pytest_run_parallel.thread_unsafe_detection.WARNINGS_IS_THREADSAFE",
}

IMPORT_MODULES = ['pytest_run_parallel', 'pytest_run_parallel.cpu_detection', 'pytest_run_parallel.plugin', 'pytest_run_parallel.thread_comparator', 'pytest_run_parallel.thread_unsafe_detection', 'pytest_run_parallel.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_run_parallel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_RUN_PARALLEL_HELP = [
    "# pytest_run_parallel - مكتبة pytest_run_parallel للغة APL",
]

_PYTEST_RUN_PARALLEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_run_parallel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_RUN_PARALLEL_CONSTS:
        return PYTEST_RUN_PARALLEL_CONSTS[word]
    if word in PYTEST_RUN_PARALLEL_FUNCS:
        return PYTEST_RUN_PARALLEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_RUN_PARALLEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_RUN_PARALLEL_TOKEN.sub(_pytest_run_parallel_replace, text)
