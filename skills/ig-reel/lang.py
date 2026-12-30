"""lang.py - the language layer the tools share. Not a command.

The language comes from the account: `Language:` in `.claude/instagram/voice.md`
(es-MX, en-US...). The skills pass it to each tool as `--lang`; only the first
two letters matter. Without `--lang` a tool guesses from the text, which is a
weak guess on a single short line.

The English paths in each tool are the original ones and stay as they were. The
Spanish lists were written, not calibrated: no Spanish sample has been measured
the way the English hooks were.
"""

import re
import sys
import unicodedata

LANGS = ("en", "es")
WORD = re.compile(r"(?:[^\W_]|[$%'’-])+")
# A capitalised word that does not open the line or a question: a named thing.
PROPER = re.compile(r"(?<!^)(?<![¿¡\"“.!?] )(?<![¿¡\"“])\b[A-ZÁÉÍÓÚÑ][a-záéíóúñü]{2,}\b",
                    re.MULTILINE)

_STOP = {
    "es": set("de la que el en y los del las un por con no una su para es lo como mas pero sus "
              "le ya si porque esta muy sin sobre tambien hay donde quien todo nos tus tu te mi".split()),
    "en": set("the a an and or but of to in on at for with is are was were be it this that i you "
              "we they my your our not if so".split()),
}


def fold(text):
    """Lower case, accents off: "Perdí" -> "perdi". For comparing, never for printing."""
    t = unicodedata.normalize("NFD", text.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def words(text):
    """Words as written, accents and ñ included. "$18,000" is one word."""
    return WORD.findall(re.sub(r"(?<=\d),(?=\d)", "", text))


def detect(text):
    if re.search(r"[¿¡ñ]", text.lower()):
        return "es"
    w = fold(text).split()
    es = sum(x.strip(".,:;!?") in _STOP["es"] for x in w)
    en = sum(x.strip(".,:;!?") in _STOP["en"] for x in w)
    if es == en:
        return "es" if re.search(r"[áéíóú]", text.lower()) else "en"
    return "es" if es > en else "en"


def resolve(value, text=""):
    """"es-MX" -> "es". No value: guess. A language with no lists falls back to English."""
    code = (value or "").strip().lower()[:2]
    if code in LANGS:
        return code
    if code:
        print(f"no word lists for '{value}', using English", file=sys.stderr)
        return "en"
    return detect(text)
