"""مولّد تلقائياً — مكتبة mon_module لـ APL.

مكتبة mon_module للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mon_module، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MON_MODULE_FUNCS = {
    "مون_مودول_ماث_وتيليتيس_اديتيون": "mon_module.math_utilities.addition",
    "مون_مودول_ماث_وتيليتيس_ديفيسيون": "mon_module.math_utilities.division",
    "مون_مودول_ماث_وتيليتيس_ديكريمينتاتيون": "mon_module.math_utilities.decrementation",
    "مون_مودول_ماث_وتيليتيس_ساوستراكتيون": "mon_module.math_utilities.soustraction",
    "مون_مودول_ماث_وتيليتيس_مودولو": "mon_module.math_utilities.modulo",
    "مون_مودول_ماث_وتيليتيس_مولتيبليكاتيون": "mon_module.math_utilities.multiplication",
    "مون_مودول_ماث_وتيليتيس_ينكريمينتاتيون": "mon_module.math_utilities.incrementation",
}

MON_MODULE_CONSTS = {
}

IMPORT_MODULES = ['mon_module', 'mon_module.math_utilities']
IMPORT_CHECK = r"(?<![\w.])(?:mon_module)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MON_MODULE_HELP = [
    "# mon_module - مكتبة mon_module للغة APL",
]

_MON_MODULE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mon_module_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MON_MODULE_CONSTS:
        return MON_MODULE_CONSTS[word]
    if word in MON_MODULE_FUNCS:
        return MON_MODULE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MON_MODULE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MON_MODULE_TOKEN.sub(_mon_module_replace, text)
