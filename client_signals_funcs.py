"""مولّد تلقائياً — مكتبة client_signals لـ APL.

مكتبة client_signals للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية client_signals، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLIENT_SIGNALS_FUNCS = {
    "كلينت_سيجنالس_كور_ابلي_هيديرس": "client_signals.core.apply_headers",
    "كلينت_سيجنالس_كور_ديتيكت": "client_signals.core.detect",
    "كلينت_سيجنالس_كور_ديتيكت_ونك": "client_signals.core.detect_once",
    "كلينت_سيجنالس_كور_ريسيت_مخزّن_فور_تيست": "client_signals.core.reset_cached_for_test",
    "كلينت_سيجنالس_كور_سانيتيز_ينفوكيد_حسب": "client_signals.core.sanitize_invoked_by",
    "كلينت_سيجنالس_كور_سيجنالس": "client_signals.core.Signals",
    "كلينت_سيجنالس_كور_كلاسيفي_بارينت_اسم": "client_signals.core.classify_parent_name",
    "كلينت_سيجنالس_كور_هل_ينتيراكتيف_ملف_فور_تيست": "client_signals.core.is_interactive_file_for_test",
    "كلينت_سيجنالس_كور_هيديرس_فور": "client_signals.core.headers_for",
    "كلينت_سيجنالس_كور_وبيراتور": "client_signals.core.operator",
    "كلينت_سيجنالس_كور_وسير_اجينت_سوفيكس": "client_signals.core.user_agent_suffix",
}

CLIENT_SIGNALS_CONSTS = {
    "كلينت_سيجنالس_افتراضي_هيدير_بريفيكس": "client_signals.DEFAULT_HEADER_PREFIX",
    "كلينت_سيجنالس_كور_MAX_ينفوكيد_BY_LEN": "client_signals.core.MAX_INVOKED_BY_LEN",
    "كلينت_سيجنالس_كور_افتراضي_هيدير_بريفيكس": "client_signals.core.DEFAULT_HEADER_PREFIX",
}

IMPORT_MODULES = ['client_signals', 'client_signals.core']
IMPORT_CHECK = r"(?<![\w.])(?:client_signals)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLIENT_SIGNALS_HELP = [
    "# client_signals - مكتبة client_signals للغة APL",
]

_CLIENT_SIGNALS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _client_signals_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLIENT_SIGNALS_CONSTS:
        return CLIENT_SIGNALS_CONSTS[word]
    if word in CLIENT_SIGNALS_FUNCS:
        return CLIENT_SIGNALS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLIENT_SIGNALS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLIENT_SIGNALS_TOKEN.sub(_client_signals_replace, text)
