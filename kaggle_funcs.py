"""مولّد تلقائياً — مكتبة kaggle لـ APL.

مكتبة kaggle للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kaggle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KAGGLE_FUNCS = {
    "كاجل_كلي_بارس_إعداد": "kaggle.cli.parse_config",
    "كاجل_كلي_بارس_اوث": "kaggle.cli.parse_auth",
    "كاجل_كلي_بارس_بينتشمارك_تاسكس": "kaggle.cli.parse_benchmark_tasks",
    "كاجل_كلي_بارس_بينتشماركس": "kaggle.cli.parse_benchmarks",
    "كاجل_كلي_بارس_بينتشماركس_اوث": "kaggle.cli.parse_benchmarks_auth",
    "كاجل_كلي_بارس_بينتشماركس_كوتا": "kaggle.cli.parse_benchmarks_quota",
    "كاجل_كلي_بارس_بينتشماركس_ليديربورد": "kaggle.cli.parse_benchmarks_leaderboard",
    "كاجل_كلي_بارس_بينتشماركس_ينيت": "kaggle.cli.parse_benchmarks_init",
    "كاجل_كلي_بارس_داتاسيتس": "kaggle.cli.parse_datasets",
    "كاجل_كلي_بارس_سيرتش": "kaggle.cli.parse_search",
    "كاجل_كلي_بارس_فورومس": "kaggle.cli.parse_forums",
    "كاجل_كلي_بارس_فيليس": "kaggle.cli.parse_files",
    "كاجل_كلي_بارس_كوتا": "kaggle.cli.parse_quota",
    "كاجل_كلي_بارس_كومبيتيتيونس": "kaggle.cli.parse_competitions",
    "كاجل_كلي_بارس_كيرنيلس": "kaggle.cli.parse_kernels",
    "كاجل_كلي_بارس_موديل_ينستانسيس": "kaggle.cli.parse_model_instances",
    "كاجل_كلي_بارس_موديل_ينستانك_فيرسيونس": "kaggle.cli.parse_model_instance_versions",
    "كاجل_كلي_بارس_موديلس": "kaggle.cli.parse_models",
    "كاجل_كلي_مين": "kaggle.cli.main",
    "كاجل_كلي_هيلب": "kaggle.cli.Help",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_بارس": "kaggle.models.kaggle_models_extended.parse",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_تاج": "kaggle.models.kaggle_models_extended.Tag",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_داتاسيت": "kaggle.models.kaggle_models_extended.Dataset",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_داتاسيت_جديد_ريسبونس": "kaggle.models.kaggle_models_extended.DatasetNewResponse",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_داتاسيت_جديد_فيرسيون_ريسبونس": "kaggle.models.kaggle_models_extended.DatasetNewVersionResponse",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_داتاسيت_فيرسيون": "kaggle.models.kaggle_models_extended.DatasetVersion",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة": "kaggle.models.kaggle_models_extended.ResumableUploadResult",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_فيليد": "kaggle.models.kaggle_models_extended.ResumableUploadResult.Failed",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_كومبليت": "kaggle.models.kaggle_models_extended.ResumableUploadResult.Complete",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_منتهي": "kaggle.models.kaggle_models_extended.ResumableUploadResult.Expired",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_ينكومبليت": "kaggle.models.kaggle_models_extended.ResumableUploadResult.Incomplete",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_سوبميت_نتيجة": "kaggle.models.kaggle_models_extended.SubmitResult",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_سوبميسيون": "kaggle.models.kaggle_models_extended.Submission",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_قائمة_فيليس_نتيجة": "kaggle.models.kaggle_models_extended.ListFilesResult",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_كومبيتيتيون": "kaggle.models.kaggle_models_extended.Competition",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_كيرنيل": "kaggle.models.kaggle_models_extended.Kernel",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_كيرنيل_بوش_ريسبونس": "kaggle.models.kaggle_models_extended.KernelPushResponse",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_ليديربورد_ينتري": "kaggle.models.kaggle_models_extended.LeaderboardEntry",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_ملف": "kaggle.models.kaggle_models_extended.File",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_ملف_جلب_حجم": "kaggle.models.kaggle_models_extended.File.get_size",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_موديل": "kaggle.models.kaggle_models_extended.Model",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_موديل_احذف_ريسبونس": "kaggle.models.kaggle_models_extended.ModelDeleteResponse",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_موديل_جديد_ريسبونس": "kaggle.models.kaggle_models_extended.ModelNewResponse",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_ميتاداتا": "kaggle.models.kaggle_models_extended.Metadata",
    "كاجل_موديلس_وبلود_ملف_وبلود_ملف": "kaggle.models.upload_file.UploadFile",
    "كاجل_موديلس_وبلود_ملف_وبلود_ملف_إلى_قاموس": "kaggle.models.upload_file.UploadFile.to_dict",
    "كاجل_موديلس_وبلود_ملف_وبلود_ملف_إلى_نص": "kaggle.models.upload_file.UploadFile.to_str",
}

KAGGLE_CONSTS = {
    "كاجل_كلي_ISSUE_تراكير_URL": "kaggle.cli.ISSUE_TRACKER_URL",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_فيليد_2": "kaggle.models.kaggle_models_extended.ResumableUploadResult.FAILED",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_كومبليت_2": "kaggle.models.kaggle_models_extended.ResumableUploadResult.COMPLETE",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_منتهي_2": "kaggle.models.kaggle_models_extended.ResumableUploadResult.EXPIRED",
    "كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_ينكومبليت_2": "kaggle.models.kaggle_models_extended.ResumableUploadResult.INCOMPLETE",
}

IMPORT_MODULES = ['kaggle', 'kaggle.api.kaggle_api_extended', 'kaggle.cli', 'kaggle.models.kaggle_models_extended', 'kaggle.models.upload_file']
IMPORT_CHECK = r"(?<![\w.])(?:kaggle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KAGGLE_HELP = [
    "# kaggle - مكتبة kaggle للغة APL",
]

_KAGGLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kaggle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KAGGLE_CONSTS:
        return KAGGLE_CONSTS[word]
    if word in KAGGLE_FUNCS:
        return KAGGLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KAGGLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KAGGLE_TOKEN.sub(_kaggle_replace, text)
