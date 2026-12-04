"""مولّد تلقائياً — مكتبة flaky لـ APL.

مكتبة flaky للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flaky، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKY_FUNCS = {
    "فلاكي_ديفاولتس_افتراضي_فلاكي_اتريبوتيس": "flaky.defaults.default_flaky_attributes",
    "فلاكي_ديفاولتس_صفّي_غلاف": "flaky.defaults.FilterWrapper",
    "فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين": "flaky.flaky_pytest_plugin.FlakyPlugin",
    "فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_أضف_سوكسيس": "flaky.flaky_pytest_plugin.FlakyPlugin.add_success",
    "فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_أضف_فيلور": "flaky.flaky_pytest_plugin.FlakyPlugin.add_failure",
    "فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_استدعاء_اند_ريبورت": "flaky.flaky_pytest_plugin.FlakyPlugin.call_and_report",
    "فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_بيتيست_ادوبتيون": "flaky.flaky_pytest_plugin.FlakyPlugin.pytest_addoption",
    "فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_بيتيست_تيرمينال_سوماري": "flaky.flaky_pytest_plugin.FlakyPlugin.pytest_terminal_summary",
    "فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_بيتيست_رونتيست_بروتوكول": "flaky.flaky_pytest_plugin.FlakyPlugin.pytest_runtest_protocol",
    "فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_بيتيست_رونتيست_سيتوب": "flaky.flaky_pytest_plugin.FlakyPlugin.pytest_runtest_setup",
    "فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_بيتيست_سيسيونفينيش": "flaky.flaky_pytest_plugin.FlakyPlugin.pytest_sessionfinish",
    "فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_بيتيست_كونفيجور": "flaky.flaky_pytest_plugin.FlakyPlugin.pytest_configure",
    "فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_كسديست": "flaky.flaky_pytest_plugin.FlakyXdist",
    "فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_كسديست_بيتيست_تيستنوديدون": "flaky.flaky_pytest_plugin.FlakyXdist.pytest_testnodedown",
    "فلاكي_فلاكي_مزخرف_فلاكي": "flaky.flaky_decorator.flaky",
    "فلاكي_مولتيبروسيس_نص_يو_مولتيبروسيسينج_نص_IO": "flaky.multiprocess_string_io.MultiprocessingStringIO",
    "فلاكي_مولتيبروسيس_نص_يو_مولتيبروسيسينج_نص_IO_اكتب": "flaky.multiprocess_string_io.MultiprocessingStringIO.write",
    "فلاكي_مولتيبروسيس_نص_يو_مولتيبروسيسينج_نص_IO_جيتفالوي": "flaky.multiprocess_string_io.MultiprocessingStringIO.getvalue",
    "فلاكي_مولتيبروسيس_نص_يو_مولتيبروسيسينج_نص_IO_وريتيلينيس": "flaky.multiprocess_string_io.MultiprocessingStringIO.writelines",
    "فلاكي_ناميس_فلاكي_ناميس": "flaky.names.FlakyNames",
    "فلاكي_ناميس_فلاكي_ناميس_عناصر": "flaky.names.FlakyNames.items",
}

FLAKY_CONSTS = {
    "فلاكي_ناميس_فلاكي_ناميس_MAX_RUNS": "flaky.names.FlakyNames.MAX_RUNS",
    "فلاكي_ناميس_فلاكي_ناميس_MIN_باسيس": "flaky.names.FlakyNames.MIN_PASSES",
    "فلاكي_ناميس_فلاكي_ناميس_RERUN_صفّي": "flaky.names.FlakyNames.RERUN_FILTER",
    "فلاكي_ناميس_فلاكي_ناميس_كورينت_RUNS": "flaky.names.FlakyNames.CURRENT_RUNS",
    "فلاكي_ناميس_فلاكي_ناميس_كورينت_باسيس": "flaky.names.FlakyNames.CURRENT_PASSES",
    "فلاكي_ناميس_فلاكي_ناميس_كورينت_يرورس": "flaky.names.FlakyNames.CURRENT_ERRORS",
}

IMPORT_MODULES = ['flaky', 'flaky.defaults', 'flaky.flaky_decorator', 'flaky.flaky_pytest_plugin', 'flaky.multiprocess_string_io', 'flaky.names']
IMPORT_CHECK = r"(?<![\w.])(?:flaky)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKY_HELP = [
    "# flaky - مكتبة flaky للغة APL",
]

_FLAKY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flaky_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKY_CONSTS:
        return FLAKY_CONSTS[word]
    if word in FLAKY_FUNCS:
        return FLAKY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKY_TOKEN.sub(_flaky_replace, text)
