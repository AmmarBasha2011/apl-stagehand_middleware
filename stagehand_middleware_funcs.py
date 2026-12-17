"""مولّد تلقائياً — مكتبة stagehand_middleware لـ APL.

مكتبة stagehand_middleware للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stagehand_middleware، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STAGEHAND_MIDDLEWARE_FUNCS = {
    "ستاجيهاند_ميدليوار_فاكاد_بوندل_بارس_بوندل": "stagehand_middleware.facade.bundle.parse_bundle",
    "ستاجيهاند_ميدليوار_فاكاد_بوندل_ستاجيهاند_فاكاد_بوندل_خطأ": "stagehand_middleware.facade.bundle.StagehandFacadeBundleError",
    "ستاجيهاند_ميدليوار_فاكاد_بوندل_فاكاد_بوندل": "stagehand_middleware.facade.bundle.facade_bundle",
    "ستاجيهاند_ميدليوار_فاكاد_بوندل_فاكاد_تولس": "stagehand_middleware.facade.bundle.facade_tools",
    "ستاجيهاند_ميدليوار_فاكاد_بوندل_فاكاد_ينستروكتيونس": "stagehand_middleware.facade.bundle.facade_instructions",
    "ستاجيهاند_ميدليوار_فاكاد_بوندل_كانونيكال_جسون": "stagehand_middleware.facade.bundle.canonical_json",
    "ستاجيهاند_ميدليوار_فاكاد_بوندل_كونتراكت_خطأ": "stagehand_middleware.facade.bundle.contract_error",
    "ستاجيهاند_ميدليوار_فاكاد_تولس_سانيتيز_خطأ_ميساج": "stagehand_middleware.facade.tools.sanitize_error_message",
    "ستاجيهاند_ميدليوار_فاكاد_تولس_ستاجيهاند_فاكاد_تولس": "stagehand_middleware.facade.tools.StagehandFacadeTools",
    "ستاجيهاند_ميدليوار_فاكاد_تولس_ستاجيهاند_فاكاد_تولس_أغلق": "stagehand_middleware.facade.tools.StagehandFacadeTools.close",
    "ستاجيهاند_ميدليوار_فاكاد_تولس_ستاجيهاند_فاكاد_تولس_سكرينشوت": "stagehand_middleware.facade.tools.StagehandFacadeTools.screenshot",
    "ستاجيهاند_ميدليوار_فاكاد_تولس_ستاجيهاند_فاكاد_تولس_سنابشوت": "stagehand_middleware.facade.tools.StagehandFacadeTools.snapshot",
    "ستاجيهاند_ميدليوار_فاكاد_تولس_ستاجيهاند_فاكاد_تولس_شغّل": "stagehand_middleware.facade.tools.StagehandFacadeTools.run",
    "ستاجيهاند_ميدليوار_فاكاد_تولس_ستاجيهاند_فاكاد_كلينوب_خطأ": "stagehand_middleware.facade.tools.StagehandFacadeCleanupError",
    "ستاجيهاند_ميدليوار_فاكاد_تولس_ستاجيهاند_فاكاد_يكسيكوتيون_خطأ": "stagehand_middleware.facade.tools.StagehandFacadeExecutionError",
    "ستاجيهاند_ميدليوار_فاكاد_تولس_ستاجيهاند_فاكاد_ينبوت_خطأ": "stagehand_middleware.facade.tools.StagehandFacadeInputError",
}

STAGEHAND_MIDDLEWARE_CONSTS = {
    "ستاجيهاند_ميدليوار_فاكاد_افتراضي_ارتيفاكت_ديريكتوري": "stagehand_middleware.facade.DEFAULT_ARTIFACT_DIRECTORY",
    "ستاجيهاند_ميدليوار_فاكاد_تولس_PAGE_كابتور_موعد_نهائي_S": "stagehand_middleware.facade.tools.PAGE_CAPTURE_DEADLINE_S",
    "ستاجيهاند_ميدليوار_فاكاد_تولس_RUN_BATCH_مهلة_MS": "stagehand_middleware.facade.tools.RUN_BATCH_TIMEOUT_MS",
    "ستاجيهاند_ميدليوار_فاكاد_تولس_TYPE_تشيكينج": "stagehand_middleware.facade.tools.TYPE_CHECKING",
    "ستاجيهاند_ميدليوار_فاكاد_تولس_افتراضي_ارتيفاكت_ديريكتوري": "stagehand_middleware.facade.tools.DEFAULT_ARTIFACT_DIRECTORY",
    "ستاجيهاند_ميدليوار_فاكاد_تولس_سكرينشوت_ارتيفاكت_NO_فولو_ERROR": "stagehand_middleware.facade.tools.SCREENSHOT_ARTIFACT_NO_FOLLOW_ERROR",
}

IMPORT_MODULES = ['stagehand_middleware', 'stagehand_middleware.facade', 'stagehand_middleware.facade.bundle', 'stagehand_middleware.facade.tools']
IMPORT_CHECK = r"(?<![\w.])(?:stagehand_middleware)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STAGEHAND_MIDDLEWARE_HELP = [
    "# stagehand_middleware - مكتبة stagehand_middleware للغة APL",
]

_STAGEHAND_MIDDLEWARE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stagehand_middleware_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STAGEHAND_MIDDLEWARE_CONSTS:
        return STAGEHAND_MIDDLEWARE_CONSTS[word]
    if word in STAGEHAND_MIDDLEWARE_FUNCS:
        return STAGEHAND_MIDDLEWARE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STAGEHAND_MIDDLEWARE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STAGEHAND_MIDDLEWARE_TOKEN.sub(_stagehand_middleware_replace, text)
