"""مولّد تلقائياً — مكتبة l18n لـ APL.

مكتبة l18n للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية l18n، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

L18N_FUNCS = {
    "ل_18_ن_ترجمة_L_18_N_أساس_طبّق": "l18n.translation.L18NBaseMap",
    "ل_18_ن_ترجمة_L_18_N_أساس_طبّق_سوبسيت": "l18n.translation.L18NBaseMap.subset",
    "ل_18_ن_ترجمة_L_18_N_طبّق": "l18n.translation.L18NMap",
    "ل_18_ن_ترجمة_L_18_N_قائمة_طبّق": "l18n.translation.L18NListMap",
    "ل_18_ن_ترجمة_L_18_N_قائمة_طبّق_سوبسيت": "l18n.translation.L18NListMap.subset",
    "ل_18_ن_ترجمة_L_18_N_كسول_سترينجس_قائمة": "l18n.translation.L18NLazyStringsList",
    "ل_18_ن_ترجمة_L_18_N_كسول_نص": "l18n.translation.L18NLazyString",
    "ل_18_ن_ترجمة_L_18_N_كسول_وبجيكت": "l18n.translation.L18NLazyObject",
    "ل_18_ن_ترجمة_ترانس": "l18n.translation.Trans",
    "ل_18_ن_ترجمة_ترانس_جيتيكست": "l18n.translation.Trans.gettext",
    "ل_18_ن_ترجمة_ترانس_ضبط": "l18n.translation.Trans.set",
    "ل_18_ن_ترجمة_ترانسلات": "l18n.translation.translate",
    "ل_18_ن_ترجمة_ضبط_لانجواج": "l18n.translation.set_language",
    "ل_18_ن_فيرسيون_جلب_جيت_تشجسيت": "l18n.version.get_git_chgset",
    "ل_18_ن_فيرسيون_جلب_فيرسيون": "l18n.version.get_version",
    "ل_18_ن_وتيلس_جلب_كاونتري_تيميزونيس": "l18n.utils.get_country_timezones",
    "ل_18_ن_وتيلس_جلب_كاونتري_كود_فروم_تز": "l18n.utils.get_country_code_from_tz",
}

L18N_CONSTS = {
}

IMPORT_MODULES = ['l18n', 'l18n.translation', 'l18n.utils', 'l18n.version']
IMPORT_CHECK = r"(?<![\w.])(?:l18n)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

L18N_HELP = [
    "# l18n - مكتبة l18n للغة APL",
]

_L18N_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _l18n_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in L18N_CONSTS:
        return L18N_CONSTS[word]
    if word in L18N_FUNCS:
        return L18N_FUNCS[word] + (open_paren or "")
    return match.group(0)


def L18N_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _L18N_TOKEN.sub(_l18n_replace, text)
