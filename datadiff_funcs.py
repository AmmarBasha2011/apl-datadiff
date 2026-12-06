"""مولّد تلقائياً — مكتبة datadiff لـ APL.

مكتبة datadiff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datadiff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATADIFF_FUNCS = {
    "داتاديف_بيانات_ديف": "datadiff.DataDiff",
    "داتاديف_بيانات_ديف_أدرج": "datadiff.DataDiff.insert",
    "داتاديف_بيانات_ديف_أدرج_مولتي": "datadiff.DataDiff.insert_multi",
    "داتاديف_بيانات_ديف_احذف": "datadiff.DataDiff.delete",
    "داتاديف_بيانات_ديف_احذف_مولتي": "datadiff.DataDiff.delete_multi",
    "داتاديف_بيانات_ديف_سترينجيفي": "datadiff.DataDiff.stringify",
    "داتاديف_بيانات_ديف_كونتيكست": "datadiff.DataDiff.context",
    "داتاديف_بيانات_ديف_كونتيكست_نهاية_كونتينير": "datadiff.DataDiff.context_end_container",
    "داتاديف_بيانات_ديف_مولتي": "datadiff.DataDiff.multi",
    "داتاديف_بيانات_ديف_نيستيد": "datadiff.DataDiff.nested",
    "داتاديف_بيانات_ديف_يكوال": "datadiff.DataDiff.equal",
    "داتاديف_بيانات_ديف_يكوال_مولتي": "datadiff.DataDiff.equal_multi",
    "داتاديف_تري_ديف_تسلسل": "datadiff.try_diff_seq",
    "داتاديف_تولس_اسيرت_الموست_يكوال": "datadiff.tools.assertAlmostEqual",
    "داتاديف_تولس_اسيرت_يكوال": "datadiff.tools.assert_equal",
    "داتاديف_ديف": "datadiff.diff",
    "داتاديف_ديف_تسلسل": "datadiff.diff_seq",
    "داتاديف_ديف_ضبط": "datadiff.diff_set",
    "داتاديف_ديف_قاموس": "datadiff.diff_dict",
    "داتاديف_ديف_نوت_يمبليمينتيد_فور_نوع": "datadiff.DiffNotImplementedForType",
    "داتاديف_ديف_نوع_خطأ": "datadiff.DiffTypeError",
    "داتاديف_ديكتيتيم": "datadiff.dictitem",
    "داتاديف_نوت_تسلسل": "datadiff.NotSequence",
    "داتاديف_نوت_هاشابل": "datadiff.NotHashable",
    "داتاديف_هاشابل": "datadiff.hashable",
    "داتاديف_ونيفيد_ديف_سترينجس": "datadiff.unified_diff_strings",
}

DATADIFF_CONSTS = {
    "داتاديف_PY2": "datadiff.PY2",
}

IMPORT_MODULES = ['datadiff', 'datadiff.tools']
IMPORT_CHECK = r"(?<![\w.])(?:datadiff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATADIFF_HELP = [
    "# datadiff - مكتبة datadiff للغة APL",
]

_DATADIFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datadiff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATADIFF_CONSTS:
        return DATADIFF_CONSTS[word]
    if word in DATADIFF_FUNCS:
        return DATADIFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATADIFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATADIFF_TOKEN.sub(_datadiff_replace, text)
