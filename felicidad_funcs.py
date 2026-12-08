"""مولّد تلقائياً — مكتبة felicidad لـ APL.

مكتبة felicidad للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية felicidad، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FELICIDAD_FUNCS = {
    "فيليسيداد_كلي_مين": "felicidad.cli.main",
    "فيليسيداد_كلي_ينستال_انيماتيون": "felicidad.cli.install_animation",
    "فيليسيداد_كور_هابينيس": "felicidad.core.Happiness",
    "فيليسيداد_كور_هابينيس_اسي_ارت": "felicidad.core.Happiness.ascii_art",
    "فيليسيداد_كور_هابينيس_افيرماتيون": "felicidad.core.Happiness.affirmation",
    "فيليسيداد_كور_هابينيس_بوست": "felicidad.core.Happiness.boost",
    "فيليسيداد_كور_هابينيس_تشريستماس": "felicidad.core.Happiness.christmas",
    "فيليسيداد_كور_هابينيس_جراتيتود": "felicidad.core.Happiness.gratitude",
    "فيليسيداد_كور_هابينيس_جلب_ليفيل": "felicidad.core.Happiness.get_level",
    "فيليسيداد_كور_هابينيس_جوك": "felicidad.core.Happiness.joke",
    "فيليسيداد_كور_هابينيس_ديلي_تيب": "felicidad.core.Happiness.daily_tip",
    "فيليسيداد_كور_هابينيس_فول_تشيكوب": "felicidad.core.Happiness.full_checkup",
    "فيليسيداد_كور_هابينيس_ميديتات": "felicidad.core.Happiness.meditate",
}

FELICIDAD_CONSTS = {
}

IMPORT_MODULES = ['felicidad', 'felicidad.cli', 'felicidad.core']
IMPORT_CHECK = r"(?<![\w.])(?:felicidad)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FELICIDAD_HELP = [
    "# felicidad - مكتبة felicidad للغة APL",
]

_FELICIDAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _felicidad_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FELICIDAD_CONSTS:
        return FELICIDAD_CONSTS[word]
    if word in FELICIDAD_FUNCS:
        return FELICIDAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FELICIDAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FELICIDAD_TOKEN.sub(_felicidad_replace, text)
