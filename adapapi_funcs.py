"""مولّد تلقائياً — مكتبة adapapi لـ APL.

مكتبة adapapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adapapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAPAPI_FUNCS = {
    "ادابابي_ادابابي_ابين": "adapapi.adapapi.Appen",
    "ادابابي_ادابابي_ابين_إنشاء_جوب": "adapapi.adapapi.Appen.create_job",
    "ادابابي_ادابابي_ابين_احذف_ونيت": "adapapi.adapapi.Appen.delete_unit",
    "ادابابي_ادابابي_ابين_بونوس_كونتريبوتور": "adapapi.adapapi.Appen.bonus_contributor",
    "ادابابي_ادابابي_ابين_تاج_أضف": "adapapi.adapapi.Appen.tag_add",
    "ادابابي_ادابابي_ابين_تاج_جلب": "adapapi.adapapi.Appen.tag_get",
    "ادابابي_ادابابي_ابين_تاج_ريبلاك": "adapapi.adapapi.Appen.tag_replace",
    "ادابابي_ادابابي_ابين_جلب_كل_جوبس": "adapapi.adapapi.Appen.get_all_jobs",
    "ادابابي_ادابابي_ابين_جلب_ونيت_حالة": "adapapi.adapapi.Appen.get_unit_state",
    "ادابابي_ادابابي_ابين_جلب_ونيت_حالة_رو": "adapapi.adapapi.Appen.get_unit_state_row",
    "ادابابي_ادابابي_ابين_جوب_جسون": "adapapi.adapapi.Appen.job_json",
    "ادابابي_ادابابي_ابين_جوب_سوماري": "adapapi.adapapi.Appen.job_summary",
    "ادابابي_ادابابي_ابين_حدّث_جوب_جسون": "adapapi.adapapi.Appen.update_job_json",
    "ادابابي_ادابابي_ابين_حدّث_ونيت_حالة": "adapapi.adapapi.Appen.update_unit_state",
    "ادابابي_ادابابي_ابين_دوبليكات_جوب": "adapapi.adapapi.Appen.duplicate_job",
    "ادابابي_ادابابي_ابين_دونلود_جوبيد": "adapapi.adapapi.Appen.download_jobid",
    "ادابابي_ادابابي_ابين_دونلود_جوبيد_قائمة": "adapapi.adapapi.Appen.download_jobid_list",
    "ادابابي_ادابابي_ابين_ديبريكات_جوب": "adapapi.adapapi.Appen.deprecate_job",
    "ادابابي_ادابابي_ابين_ريجينيرات_جوبيد": "adapapi.adapapi.Appen.regenerate_jobid",
    "ادابابي_ادابابي_ابين_صفّي_جوبس_حسب_تاج": "adapapi.adapapi.Appen.filter_jobs_by_tag",
    "ادابابي_ادابابي_ابين_صفّي_جوبس_حسب_تيتل": "adapapi.adapapi.Appen.filter_jobs_by_title",
    "ادابابي_ادابابي_ابين_صفّي_جوبس_حسب_كوبيد_فروم": "adapapi.adapapi.Appen.filter_jobs_by_copied_from",
    "ادابابي_ادابابي_ابين_قسّم_كولومن": "adapapi.adapapi.Appen.split_column",
    "ادابابي_ادابابي_ابين_وبلود": "adapapi.adapapi.Appen.upload",
    "ادابابي_ادابابي_ابين_ونيت_جسون": "adapapi.adapapi.Appen.unit_json",
    "ادابابي_ادابابي_ابين_ينتيرنال_لاونتش": "adapapi.adapapi.Appen.internal_launch",
}

ADAPAPI_CONSTS = {
}

IMPORT_MODULES = ['adapapi', 'adapapi.adapapi']
IMPORT_CHECK = r"(?<![\w.])(?:adapapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAPAPI_HELP = [
    "# adapapi - مكتبة adapapi للغة APL",
]

_ADAPAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adapapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAPAPI_CONSTS:
        return ADAPAPI_CONSTS[word]
    if word in ADAPAPI_FUNCS:
        return ADAPAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAPAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAPAPI_TOKEN.sub(_adapapi_replace, text)
