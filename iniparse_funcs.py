"""مولّد تلقائياً — مكتبة iniparse لـ APL.

تحليل ملفات INI.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iniparse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INIPARSE_FUNCS = {
    "إيني_بارس_إعداد_إعداد_ناميسباك": "iniparse.config.ConfigNamespace",
    "إيني_بارس_إعداد_باسيك_إعداد": "iniparse.config.BasicConfig",
    "إيني_بارس_إعداد_حدّث_إعداد": "iniparse.config.update_config",
    "إيني_بارس_إعداد_ونديفينيد": "iniparse.config.Undefined",
    "إيني_بارس_كومبات_إعداد_بارسير": "iniparse.compat.ConfigParser",
    "إيني_بارس_كومبات_إعداد_بارسير_جلب": "iniparse.compat.ConfigParser.get",
    "إيني_بارس_كومبات_إعداد_بارسير_عناصر": "iniparse.compat.ConfigParser.items",
    "إيني_بارس_كومبات_إعداد_قاموس": "iniparse.compat.ConfigDict",
    "إيني_بارس_كومبات_راو_إعداد_بارسير": "iniparse.compat.RawConfigParser",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_أضف_سيكتيون": "iniparse.compat.RawConfigParser.add_section",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_احذف_خيار": "iniparse.compat.RawConfigParser.remove_option",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_احذف_سيكتيون": "iniparse.compat.RawConfigParser.remove_section",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_اقرأ": "iniparse.compat.RawConfigParser.read",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_اكتب": "iniparse.compat.RawConfigParser.write",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_جلب": "iniparse.compat.RawConfigParser.get",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_جيتبولين": "iniparse.compat.RawConfigParser.getboolean",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_جيتفلوت": "iniparse.compat.RawConfigParser.getfloat",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_جيتينت": "iniparse.compat.RawConfigParser.getint",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_خيارات": "iniparse.compat.RawConfigParser.options",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_ديفاولتس": "iniparse.compat.RawConfigParser.defaults",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_ريدفب": "iniparse.compat.RawConfigParser.readfp",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_سيكتيونس": "iniparse.compat.RawConfigParser.sections",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_ضبط": "iniparse.compat.RawConfigParser.set",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_عناصر": "iniparse.compat.RawConfigParser.items",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_وبتيونكسفورم": "iniparse.compat.RawConfigParser.optionxform",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_يملك_خيار": "iniparse.compat.RawConfigParser.has_option",
    "إيني_بارس_كومبات_راو_إعداد_بارسير_يملك_سيكتيون": "iniparse.compat.RawConfigParser.has_section",
    "إيني_بارس_كومبات_ساف_إعداد_بارسير": "iniparse.compat.SafeConfigParser",
    "إيني_بارس_كومبات_ساف_إعداد_بارسير_ضبط": "iniparse.compat.SafeConfigParser.set",
    "إيني_بارس_وتيلس_تيدي": "iniparse.utils.tidy",
    "إيني_بارس_وتيلس_تيدي_سيكتيون": "iniparse.utils.tidy_section",
    "إيني_بارس_يني_INI_إعداد": "iniparse.ini.INIConfig",
    "إيني_بارس_يني_INI_سيكتيون": "iniparse.ini.INISection",
    "إيني_بارس_يني_تشانج_كومينت_سينتاكس": "iniparse.ini.change_comment_syntax",
    "إيني_بارس_يني_خيار_سطر": "iniparse.ini.OptionLine",
    "إيني_بارس_يني_خيار_سطر_إلى_نص": "iniparse.ini.OptionLine.to_string",
    "إيني_بارس_يني_خيار_سطر_بارس": "iniparse.ini.OptionLine.parse",
    "إيني_بارس_يني_ريدلين_مكرر": "iniparse.ini.readline_iterator",
    "إيني_بارس_يني_سطر_كونتينير": "iniparse.ini.LineContainer",
    "إيني_بارس_يني_سطر_كونتينير_أضف": "iniparse.ini.LineContainer.add",
    "إيني_بارس_يني_سطر_كونتينير_جد": "iniparse.ini.LineContainer.find",
    "إيني_بارس_يني_سطر_كونتينير_جلب_اسم": "iniparse.ini.LineContainer.get_name",
    "إيني_بارس_يني_سطر_كونتينير_جلب_سطر_رقم": "iniparse.ini.LineContainer.get_line_number",
    "إيني_بارس_يني_سطر_كونتينير_جلب_قيمة": "iniparse.ini.LineContainer.get_value",
    "إيني_بارس_يني_سطر_كونتينير_ضبط_اسم": "iniparse.ini.LineContainer.set_name",
    "إيني_بارس_يني_سطر_كونتينير_ضبط_قيمة": "iniparse.ini.LineContainer.set_value",
    "إيني_بارس_يني_سطر_كونتينير_فينديتير": "iniparse.ini.LineContainer.finditer",
    "إيني_بارس_يني_سطر_كونتينير_مدّد": "iniparse.ini.LineContainer.extend",
    "إيني_بارس_يني_سطر_نوع": "iniparse.ini.LineType",
    "إيني_بارس_يني_سطر_نوع_إلى_نص": "iniparse.ini.LineType.to_string",
    "إيني_بارس_يني_سيكتيون_سطر": "iniparse.ini.SectionLine",
    "إيني_بارس_يني_سيكتيون_سطر_إلى_نص": "iniparse.ini.SectionLine.to_string",
    "إيني_بارس_يني_سيكتيون_سطر_بارس": "iniparse.ini.SectionLine.parse",
    "إيني_بارس_يني_كومينت_سطر": "iniparse.ini.CommentLine",
    "إيني_بارس_يني_كومينت_سطر_إلى_نص": "iniparse.ini.CommentLine.to_string",
    "إيني_بارس_يني_كومينت_سطر_بارس": "iniparse.ini.CommentLine.parse",
    "إيني_بارس_يني_كونتينواتيون_سطر": "iniparse.ini.ContinuationLine",
    "إيني_بارس_يني_كونتينواتيون_سطر_إلى_نص": "iniparse.ini.ContinuationLine.to_string",
    "إيني_بارس_يني_كونتينواتيون_سطر_بارس": "iniparse.ini.ContinuationLine.parse",
    "إيني_بارس_يني_لوير": "iniparse.ini.lower",
    "إيني_بارس_يني_ماك_كومينت": "iniparse.ini.make_comment",
    "إيني_بارس_يني_يمبتي_سطر": "iniparse.ini.EmptyLine",
    "إيني_بارس_يني_يمبتي_سطر_إلى_نص": "iniparse.ini.EmptyLine.to_string",
    "إيني_بارس_يني_يمبتي_سطر_بارس": "iniparse.ini.EmptyLine.parse",
}

INIPARSE_CONSTS = {
    "إيني_بارس_MAX_ينتيربولاتيون_DEPTH": "iniparse.MAX_INTERPOLATION_DEPTH",
    "إيني_بارس_إعداد_TYPE_تشيكينج": "iniparse.config.TYPE_CHECKING",
    "إيني_بارس_ديفاولتسيكت": "iniparse.DEFAULTSECT",
    "إيني_بارس_كومبات_MAX_ينتيربولاتيون_DEPTH": "iniparse.compat.MAX_INTERPOLATION_DEPTH",
    "إيني_بارس_كومبات_ديفاولتسيكت": "iniparse.compat.DEFAULTSECT",
    "إيني_بارس_كونفيجبارسير_MAX_ينتيربولاتيون_DEPTH": "iniparse.configparser.MAX_INTERPOLATION_DEPTH",
    "إيني_بارس_كونفيجبارسير_ديفاولتسيكت": "iniparse.configparser.DEFAULTSECT",
    "إيني_بارس_وتيلس_TYPE_تشيكينج": "iniparse.utils.TYPE_CHECKING",
    "إيني_بارس_يني_TYPE_تشيكينج": "iniparse.ini.TYPE_CHECKING",
    "إيني_بارس_يني_ديفاولتسيكت": "iniparse.ini.DEFAULTSECT",
}

IMPORT_MODULES = ['iniparse', 'iniparse.compat', 'iniparse.config', 'iniparse.configparser', 'iniparse.ini', 'iniparse.utils']
IMPORT_CHECK = r"(?<![\w.])(?:iniparse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INIPARSE_HELP = [
    "# iniparse - تحليل ملفات INI",
]

_INIPARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iniparse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INIPARSE_CONSTS:
        return INIPARSE_CONSTS[word]
    if word in INIPARSE_FUNCS:
        return INIPARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INIPARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INIPARSE_TOKEN.sub(_iniparse_replace, text)
