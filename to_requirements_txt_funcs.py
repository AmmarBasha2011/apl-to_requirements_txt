"""مولّد تلقائياً — مكتبة to_requirements_txt لـ APL.

مكتبة requirements_txt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية requirements_txt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TO_REQUIREMENTS_TXT_FUNCS = {
    "ريكويريمينتس_تكست_كوماندس_إعداد_سيرفيك_ضبط_إعداد": "requirements_txt.commands.config.service.set_config",
    "ريكويريمينتس_تكست_كوماندس_شو_سيرفيك_شو_ريكويريمينتس_تكست": "requirements_txt.commands.show.service.show_requirements_txt",
    "ريكويريمينتس_تكست_كوماندس_ينستال_سيرفيك_ينستال": "requirements_txt.commands.install.service.install",
    "ريكويريمينتس_تكست_كوماندس_ينيت_سيرفيك_ينستال_فور_فينف": "requirements_txt.commands.init.service.install_for_venv",
    "ريكويريمينتس_تكست_كوماندس_ينيت_سيرفيك_ينيت_فيرتوال_ينف": "requirements_txt.commands.init.service.init_virtual_env",
    "ريكويريمينتس_تكست_وتيلس_إعداد_اقرأ_إعداد": "requirements_txt.utils.config.read_config",
    "ريكويريمينتس_تكست_وتيلس_إعداد_جلب_إعداد_قيمة": "requirements_txt.utils.config.get_config_value",
    "ريكويريمينتس_تكست_وتيلس_إعداد_جلب_الويد_أنواع": "requirements_txt.utils.config.get_allowed_types",
    "ريكويريمينتس_تكست_وتيلس_إعداد_ساف_إعداد": "requirements_txt.utils.config.save_config",
    "ريكويريمينتس_تكست_وتيلس_ابداتا_أدرج_اب_باثس": "requirements_txt.utils.appdata.insert_app_paths",
    "ريكويريمينتس_تكست_وتيلس_ابداتا_جلب_اب_باثس": "requirements_txt.utils.appdata.get_app_paths",
    "ريكويريمينتس_تكست_وتيلس_ابداتا_فاليدات_اب_بيانات": "requirements_txt.utils.appdata.validate_app_data",
    "ريكويريمينتس_تكست_وتيلس_ابداتا_فاليدات_اب_بيانات_مزخرف": "requirements_txt.utils.appdata.validate_app_data_decorator",
    "ريكويريمينتس_تكست_وتيلس_بيب_بارسيرس_بارس_باكاجيس_ناميس": "requirements_txt.utils.pip.parsers.parse_packages_names",
    "ريكويريمينتس_تكست_وتيلس_بيب_بارسيرس_بارس_ريكويريمينتس_تكست": "requirements_txt.utils.pip.parsers.parse_requirements_txt",
    "ريكويريمينتس_تكست_وتيلس_بيب_بارسيرس_جلب_باكاج_اسم": "requirements_txt.utils.pip.parsers.get_package_name",
    "ريكويريمينتس_تكست_وتيلس_بيب_بارسيرس_جلب_باكاج_فيرسيون": "requirements_txt.utils.pip.parsers.get_package_version",
    "ريكويريمينتس_تكست_وتيلس_بيب_بارسيرس_جلب_باكاجيس_معلومات": "requirements_txt.utils.pip.parsers.get_packages_info",
    "ريكويريمينتس_تكست_وتيلس_بيب_ريستريكتيونس_تشيك_جيت_فقط_ريستريكتيون": "requirements_txt.utils.pip.restrictions.check_git_only_restriction",
    "ريكويريمينتس_تكست_وتيلس_بيب_ريستريكتيونس_جلب_ريكويريمينتس_تكست_مسار": "requirements_txt.utils.pip.restrictions.get_requirements_txt_path",
    "ريكويريمينتس_تكست_وتيلس_بيب_سيرفيك_أضف_ينستاليد_باكاجيس_إلى_ريكويريمينتس_تكست": "requirements_txt.utils.pip.service.add_installed_packages_to_requirements_txt",
    "ريكويريمينتس_تكست_وتيلس_بيب_سيرفيك_احذف_ونينستاليد_باكاجيس_فروم_ريكويريمينتس_تكست": "requirements_txt.utils.pip.service.remove_uninstalled_packages_from_requirements_txt",
    "ريكويريمينتس_تكست_وتيلس_بيب_سيرفيك_كلوستير_باكاج_ناميس": "requirements_txt.utils.pip.service.cluster_package_names",
    "ريكويريمينتس_تكست_وتيلس_بيب_سيرفيك_هل_باكاج_فولدير": "requirements_txt.utils.pip.service.is_package_folder",
    "ريكويريمينتس_تكست_وتيلس_تسجيل_شو_كل_دون_ميساج": "requirements_txt.utils.logging.show_all_done_message",
    "ريكويريمينتس_تكست_وتيلس_تسجيل_ضبط_فيربوس": "requirements_txt.utils.logging.set_verbose",
    "ريكويريمينتس_تكست_وتيلس_تشيك_هل_بيب_اسم": "requirements_txt.utils.check.is_pip_name",
    "ريكويريمينتس_تكست_وتيلس_كروسبلاتفورم_جلب_ديستيناتيون_كوماند": "requirements_txt.utils.crossplatform.get_destination_command",
    "ريكويريمينتس_تكست_وتيلس_مسار_جد_فيرتوالينف": "requirements_txt.utils.path.find_virtualenv",
    "ريكويريمينتس_تكست_وتيلس_مسار_جلب_بيب_مسار": "requirements_txt.utils.path.get_pip_path",
    "ريكويريمينتس_تكست_وتيلس_مسار_جلب_بيثون_مسار": "requirements_txt.utils.path.get_python_path",
    "ريكويريمينتس_تكست_وتيلس_وفيريد_وفيريد_بيب": "requirements_txt.utils.override.override_pip",
}

TO_REQUIREMENTS_TXT_CONSTS = {
    "ريكويريمينتس_تكست_ستاتيك_جديد_بيب_PIP_RT_فيرسيون": "requirements_txt.static.new_pip.PIP_RT_VERSION",
    "ريكويريمينتس_تكست_وتيلس_تسجيل_ALL_DONE": "requirements_txt.utils.logging.ALL_DONE",
    "ريكويريمينتس_تكست_وتيلس_كونستس_ALL_DONE": "requirements_txt.utils.consts.ALL_DONE",
}

IMPORT_MODULES = ['requirements_txt', 'requirements_txt.commands.config.service', 'requirements_txt.commands.init.service', 'requirements_txt.commands.install.service', 'requirements_txt.commands.show.service', 'requirements_txt.static.new_pip', 'requirements_txt.utils.appdata', 'requirements_txt.utils.check', 'requirements_txt.utils.config', 'requirements_txt.utils.consts', 'requirements_txt.utils.crossplatform', 'requirements_txt.utils.logging', 'requirements_txt.utils.override', 'requirements_txt.utils.path', 'requirements_txt.utils.pip.parsers', 'requirements_txt.utils.pip.restrictions', 'requirements_txt.utils.pip.service']
IMPORT_CHECK = r"(?<![\w.])(?:requirements_txt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TO_REQUIREMENTS_TXT_HELP = [
    "# to_requirements_txt - مكتبة requirements_txt للغة APL",
]

_TO_REQUIREMENTS_TXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _to_requirements_txt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TO_REQUIREMENTS_TXT_CONSTS:
        return TO_REQUIREMENTS_TXT_CONSTS[word]
    if word in TO_REQUIREMENTS_TXT_FUNCS:
        return TO_REQUIREMENTS_TXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TO_REQUIREMENTS_TXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TO_REQUIREMENTS_TXT_TOKEN.sub(_to_requirements_txt_replace, text)
