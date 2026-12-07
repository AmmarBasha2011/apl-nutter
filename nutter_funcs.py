"""مولّد تلقائياً — مكتبة nutter لـ APL.

مكتبة cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NUTTER_FUNCS = {
    "كلي_ريبورتسمان_جلب_ريبورت_وريتير_ماناجير": "cli.reportsman.get_report_writer_manager",
    "كلي_ريبورتسمان_ريبورت_وريتير_ماناجير": "cli.reportsman.ReportWriterManager",
    "كلي_ريبورتسمان_ريبورت_وريتير_ماناجير_أضف_نتيجة": "cli.reportsman.ReportWriterManager.add_result",
    "كلي_ريبورتسمان_ريبورت_وريتير_ماناجير_اكتب": "cli.reportsman.ReportWriterManager.write",
    "كلي_ريبورتسمان_ريبورت_وريتير_ماناجير_بروفيديرس_ناميس": "cli.reportsman.ReportWriterManager.providers_names",
    "كلي_ريبورتسمان_ريبورت_وريتير_ماناجير_يملك_بروفيديرس": "cli.reportsman.ReportWriterManager.has_providers",
    "كلي_ريبورتسمان_ريبورت_وريتيرس": "cli.reportsman.ReportWriters",
    "كلي_ريبورتسمان_ريبورت_وريتيرس_أنواع": "cli.reportsman.ReportWritersTypes",
    "كلي_ريسولتسفاليداتور_تيست_كاس_فيلور_استثناء": "cli.resultsvalidator.TestCaseFailureException",
    "كلي_ريسولتسفاليداتور_جوب_يكسيكوتيون_فيلور_استثناء": "cli.resultsvalidator.JobExecutionFailureException",
    "كلي_ريسولتسفاليداتور_نوتيبوك_يكسيكوتيون_فيلور_استثناء": "cli.resultsvalidator.NotebookExecutionFailureException",
    "كلي_ريسولتسفاليداتور_يكسيكوتيون_ريسولتس_فاليداتور": "cli.resultsvalidator.ExecutionResultsValidator",
    "كلي_ريسولتسفاليداتور_يكسيكوتيون_ريسولتس_فاليداتور_فاليدات": "cli.resultsvalidator.ExecutionResultsValidator.validate",
    "كلي_ريسولتسفاليداتور_ينفاليد_نوتيبوك_اوتبوت_استثناء": "cli.resultsvalidator.InvalidNotebookOutputException",
    "كلي_نوتيركلي_جلب_كلي_فيرسيون": "cli.nuttercli.get_cli_version",
    "كلي_نوتيركلي_جلب_كلي_هيدير": "cli.nuttercli.get_cli_header",
    "كلي_نوتيركلي_مين": "cli.nuttercli.main",
    "كلي_نوتيركلي_نوتير_CLI": "cli.nuttercli.NutterCLI",
    "كلي_نوتيركلي_نوتير_CLI_شغّل": "cli.nuttercli.NutterCLI.run",
    "كلي_نوتيركلي_نوتير_CLI_قائمة": "cli.nuttercli.NutterCLI.list",
    "كلي_يفينثاندليرس_كونسول_يفينت_هاندلير": "cli.eventhandlers.ConsoleEventHandler",
    "كلي_يفينثاندليرس_كونسول_يفينت_هاندلير_هاندل": "cli.eventhandlers.ConsoleEventHandler.handle",
}

NUTTER_CONSTS = {
    "كلي_ريبورتسمان_ريبورت_وريتيرس_JUNIT": "cli.reportsman.ReportWriters.JUNIT",
    "كلي_ريبورتسمان_ريبورت_وريتيرس_TAGS": "cli.reportsman.ReportWriters.TAGS",
    "كلي_نوتيركلي_BUILD_رقم_ENV_VAR": "cli.nuttercli.BUILD_NUMBER_ENV_VAR",
    "كلي_نوتيركلي_افتراضي_POLL_WAIT_TIME": "cli.nuttercli.DEFAULT_POLL_WAIT_TIME",
}

IMPORT_MODULES = ['cli', 'cli.eventhandlers', 'cli.nuttercli', 'cli.reportsman', 'cli.resultsvalidator']
IMPORT_CHECK = r"(?<![\w.])(?:cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NUTTER_HELP = [
    "# nutter - مكتبة cli للغة APL",
]

_NUTTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nutter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NUTTER_CONSTS:
        return NUTTER_CONSTS[word]
    if word in NUTTER_FUNCS:
        return NUTTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NUTTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NUTTER_TOKEN.sub(_nutter_replace, text)
