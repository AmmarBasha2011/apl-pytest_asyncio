"""مولّد تلقائياً — مكتبة pytest_asyncio لـ APL.

مكتبة pytest_asyncio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_asyncio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_ASYNCIO_FUNCS = {
    "بيتيست_اسينسيو_بلوجين_اسينك_جينيراتور": "pytest_asyncio.plugin.AsyncGenerator",
    "بيتيست_اسينسيو_بلوجين_اسينك_ستاتيك_ميثود": "pytest_asyncio.plugin.AsyncStaticMethod",
    "بيتيست_اسينسيو_بلوجين_اسينك_هيبوثيسيس_تيست": "pytest_asyncio.plugin.AsyncHypothesisTest",
    "بيتيست_اسينسيو_بلوجين_اسينك_هيبوثيسيس_تيست_سيتوب": "pytest_asyncio.plugin.AsyncHypothesisTest.setup",
    "بيتيست_اسينسيو_بلوجين_بيتيست_ادوبتيون": "pytest_asyncio.plugin.pytest_addoption",
    "بيتيست_اسينسيو_بلوجين_بيتيست_اسينسيو_خطأ": "pytest_asyncio.plugin.PytestAsyncioError",
    "بيتيست_اسينسيو_بلوجين_بيتيست_اسينسيو_سبيكس": "pytest_asyncio.plugin.PytestAsyncioSpecs",
    "بيتيست_اسينسيو_بلوجين_بيتيست_اسينسيو_سبيكس_بيتيست_اسينسيو_لوب_فاكتوريس": "pytest_asyncio.plugin.PytestAsyncioSpecs.pytest_asyncio_loop_factories",
    "بيتيست_اسينسيو_بلوجين_بيتيست_اسينسيو_فونكتيون": "pytest_asyncio.plugin.PytestAsyncioFunction",
    "بيتيست_اسينسيو_بلوجين_بيتيست_اسينسيو_فونكتيون_رونتيست": "pytest_asyncio.plugin.PytestAsyncioFunction.runtest",
    "بيتيست_اسينسيو_بلوجين_بيتيست_اسينسيو_فونكتيون_سيتوب": "pytest_asyncio.plugin.PytestAsyncioFunction.setup",
    "بيتيست_اسينسيو_بلوجين_بيتيست_اسينسيو_فونكتيون_عنصر_سوبكلاس_فور": "pytest_asyncio.plugin.PytestAsyncioFunction.item_subclass_for",
    "بيتيست_اسينسيو_بلوجين_بيتيست_بيفونك_استدعاء": "pytest_asyncio.plugin.pytest_pyfunc_call",
    "بيتيست_اسينسيو_بلوجين_بيتيست_بيكوليكت_ماكيتيم_كونفيرت_اسينك_فونكتيونس_إلى_سوبكلاس": "pytest_asyncio.plugin.pytest_pycollect_makeitem_convert_async_functions_to_subclass",
    "بيتيست_اسينسيو_بلوجين_بيتيست_جينيرات_تيستس": "pytest_asyncio.plugin.pytest_generate_tests",
    "بيتيست_اسينسيو_بلوجين_بيتيست_ريبورت_هيدير": "pytest_asyncio.plugin.pytest_report_header",
    "بيتيست_اسينسيو_بلوجين_بيتيست_فيكستور_سيتوب": "pytest_asyncio.plugin.pytest_fixture_setup",
    "بيتيست_اسينسيو_بلوجين_بيتيست_كونفيجور": "pytest_asyncio.plugin.pytest_configure",
    "بيتيست_اسينسيو_بلوجين_فيكستور": "pytest_asyncio.plugin.fixture",
    "بيتيست_اسينسيو_بلوجين_كوراوتين": "pytest_asyncio.plugin.Coroutine",
    "بيتيست_اسينسيو_بلوجين_نمط": "pytest_asyncio.plugin.Mode",
    "بيتيست_اسينسيو_بلوجين_هل_اسينك_تيست": "pytest_asyncio.plugin.is_async_test",
}

PYTEST_ASYNCIO_CONSTS = {
    "بيتيست_اسينسيو_بلوجين_TYPE_تشيكينج": "pytest_asyncio.plugin.TYPE_CHECKING",
    "بيتيست_اسينسيو_بلوجين_اسينسيو_MODE_HELP": "pytest_asyncio.plugin.ASYNCIO_MODE_HELP",
    "بيتيست_اسينسيو_بلوجين_نمط_AUTO": "pytest_asyncio.plugin.Mode.AUTO",
    "بيتيست_اسينسيو_بلوجين_نمط_صارم": "pytest_asyncio.plugin.Mode.STRICT",
}

IMPORT_MODULES = ['pytest_asyncio', 'pytest_asyncio.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_asyncio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_ASYNCIO_HELP = [
    "# pytest_asyncio - مكتبة pytest_asyncio للغة APL",
]

_PYTEST_ASYNCIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_asyncio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_ASYNCIO_CONSTS:
        return PYTEST_ASYNCIO_CONSTS[word]
    if word in PYTEST_ASYNCIO_FUNCS:
        return PYTEST_ASYNCIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_ASYNCIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_ASYNCIO_TOKEN.sub(_pytest_asyncio_replace, text)
