"""مولّد تلقائياً — مكتبة glob2 لـ APL.

مكتبة glob2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية glob2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GLOB2_FUNCS = {
    "جلوب_2_فنماتش_ترانسلات": "glob2.fnmatch.translate",
    "جلوب_2_فنماتش_صفّي": "glob2.fnmatch.filter",
    "جلوب_2_فنماتش_فنماتش": "glob2.fnmatch.fnmatch",
    "جلوب_2_فنماتش_فنماتشكاس": "glob2.fnmatch.fnmatchcase",
    "جلوب_2_كومبات_الأقل_حديثاً_ذاكرة_مؤقتة": "glob2.compat.lru_cache",
    "جلوب_2_يمبل_جلوبير": "glob2.impl.Globber",
    "جلوب_2_يمبل_جلوبير_جلوب": "glob2.impl.Globber.glob",
    "جلوب_2_يمبل_جلوبير_ريسولف_باتيرن": "glob2.impl.Globber.resolve_pattern",
    "جلوب_2_يمبل_جلوبير_ليستدير": "glob2.impl.Globber.listdir",
    "جلوب_2_يمبل_جلوبير_والك": "glob2.impl.Globber.walk",
    "جلوب_2_يمبل_جلوبير_يجلوب": "glob2.impl.Globber.iglob",
    "جلوب_2_يمبل_جلوبير_يسدير": "glob2.impl.Globber.isdir",
    "جلوب_2_يمبل_جلوبير_يسلينك": "glob2.impl.Globber.islink",
    "جلوب_2_يمبل_جلوبير_يكسيستس": "glob2.impl.Globber.exists",
    "جلوب_2_يمبل_يملك_ماجيك": "glob2.impl.has_magic",
}

GLOB2_CONSTS = {
}

IMPORT_MODULES = ['glob2', 'glob2.compat', 'glob2.fnmatch', 'glob2.impl']
IMPORT_CHECK = r"(?<![\w.])(?:glob2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GLOB2_HELP = [
    "# glob2 - مكتبة glob2 للغة APL",
]

_GLOB2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _glob2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GLOB2_CONSTS:
        return GLOB2_CONSTS[word]
    if word in GLOB2_FUNCS:
        return GLOB2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GLOB2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GLOB2_TOKEN.sub(_glob2_replace, text)
