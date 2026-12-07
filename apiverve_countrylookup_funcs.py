"""مولّد تلقائياً — مكتبة apiverve_countrylookup لـ APL.

مكتبة apiverve_countrylookup للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apiverve_countrylookup، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APIVERVE_COUNTRYLOOKUP_FUNCS = {
    "ابيفيرف_كاونتريلوكوب_ابي_كلينت_فاليداتيون_خطأ": "apiverve_countrylookup.apiClient.ValidationError",
    "ابيفيرف_كاونتريلوكوب_ابي_كلينت_كاونتريلوكوب_API_كلينت": "apiverve_countrylookup.apiClient.CountrylookupAPIClient",
    "ابيفيرف_كاونتريلوكوب_ابي_كلينت_كاونتريلوكوب_API_كلينت_أغلق": "apiverve_countrylookup.apiClient.CountrylookupAPIClient.close",
    "ابيفيرف_كاونتريلوكوب_ابي_كلينت_كاونتريلوكوب_API_كلينت_خطأ": "apiverve_countrylookup.apiClient.CountrylookupAPIClientError",
    "ابيفيرف_كاونتريلوكوب_ابي_كلينت_كاونتريلوكوب_API_كلينت_يكسيكوت": "apiverve_countrylookup.apiClient.CountrylookupAPIClient.execute",
    "ابيفيرف_كاونتريلوكوب_يكسيبتيونس_كاونتريلوكوب_كاونتري_لوكوب_API_خطأ": "apiverve_countrylookup.exceptions.CountrylookupCountryLookupAPIError",
}

APIVERVE_COUNTRYLOOKUP_CONSTS = {
}

IMPORT_MODULES = ['apiverve_countrylookup', 'apiverve_countrylookup.apiClient', 'apiverve_countrylookup.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:apiverve_countrylookup)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APIVERVE_COUNTRYLOOKUP_HELP = [
    "# apiverve_countrylookup - مكتبة apiverve_countrylookup للغة APL",
]

_APIVERVE_COUNTRYLOOKUP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apiverve_countrylookup_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APIVERVE_COUNTRYLOOKUP_CONSTS:
        return APIVERVE_COUNTRYLOOKUP_CONSTS[word]
    if word in APIVERVE_COUNTRYLOOKUP_FUNCS:
        return APIVERVE_COUNTRYLOOKUP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APIVERVE_COUNTRYLOOKUP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APIVERVE_COUNTRYLOOKUP_TOKEN.sub(_apiverve_countrylookup_replace, text)
