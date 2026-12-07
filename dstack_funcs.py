"""مولّد تلقائياً — مكتبة dstack لـ APL.

مكتبة dstack للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dstack، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DSTACK_FUNCS = {
    "دستاك_ابي_سيرفير_API_كلينت": "dstack.api.server.APIClient",
    "دستاك_ابي_سيرفير_API_كلينت_أغلق": "dstack.api.server.APIClient.close",
    "دستاك_ابي_سيرفير_API_كلينت_جلب_توكين_هاش": "dstack.api.server.APIClient.get_token_hash",
    "دستاك_ابي_سيرفير_وتيلس_بول_شغّل": "dstack.api.server.utils.poll_run",
    "دستاك_ابي_وتيلس_حمّل_بروفيل": "dstack.api.utils.load_profile",
    "دستاك_ابي_وتيلس_حمّل_كونفيجوراتيون": "dstack.api.utils.load_configuration",
}

DSTACK_CONSTS = {
    "دستاك_بلوجينس_بويلتين_ريست_بلوجين_بلوجين_سيرفيك_URI_ENV_VAR_NAME": "dstack.plugins.builtin.rest_plugin.PLUGIN_SERVICE_URI_ENV_VAR_NAME",
}

IMPORT_MODULES = ['dstack', 'dstack.api.server', 'dstack.api.server.utils', 'dstack.api.utils', 'dstack.plugins.builtin.rest_plugin']
IMPORT_CHECK = r"(?<![\w.])(?:dstack)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DSTACK_HELP = [
    "# dstack - مكتبة dstack للغة APL",
]

_DSTACK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dstack_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DSTACK_CONSTS:
        return DSTACK_CONSTS[word]
    if word in DSTACK_FUNCS:
        return DSTACK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DSTACK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DSTACK_TOKEN.sub(_dstack_replace, text)
