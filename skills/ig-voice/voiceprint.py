#!/usr/bin/env python3
"""voiceprint.py - measure how someone talks, from transcripts of them talking.

    python3 voiceprint.py take1.srt take2.txt --lang es-MX

Input: .srt, .vtt or .txt. Pace needs timings; sentence length needs
punctuation. Writing measures how they write, which is not how they talk.
"""
import argparse
import collections
import os
import re
import statistics
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ig-reel"))
import lang as L  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

TIME = re.compile(r"(?:(\d+):)?(\d{2}):(\d{2})[,.](\d{3})\s*-->\s*(?:(\d+):)?(\d{2}):(\d{2})[,.](\d{3})")
FILLERS = {"es": ["o sea", "este", "eh", "bueno", "pues", "como que", "digamos", "basicamente", "literalmente", "tipo"],
           "en": ["um", "uh", "like", "you know", "basically", "actually", "literally", "kind of", "i mean"]}
STOP = {"es": set("de la que el en y a los se del las un por con no una su para es al lo como mas pero le ya o si me te mi tu".split()),
        "en": set("the a an and or but of to in on at for with is are was it this that i you we my your so".split())}
ADDRESS = {"es": {"tu": r"\b(tu|tienes|puedes|quieres|sabes|eres|estas|haces|contigo)\b",
                  "usted": r"\busted\b", "ustedes": r"\bustedes\b", "vos": r"\b(vos|tenes|podes|queres|sos)\b"},
           "en": {"you": r"\byou\b|\byour\b"}}


def read(path):
    text, spans = [], []
    for line in open(path, encoding="utf-8-sig", errors="replace").read().splitlines():
        m = TIME.search(line)
        if m:
            g = [int(x or 0) for x in m.groups()]
            spans.append((g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000, g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000))
        elif line.strip() and not line.strip().isdigit() and not line.startswith(("WEBVTT", "NOTE", "Kind:", "Language:")):
            clean = re.sub(r"<[^>]+>", "", line.strip())
            if not text or clean != text[-1]:          # rolling auto-captions repeat lines
                text.append(clean)
    secs = max(e for _, e in spans) - min(s for s, _ in spans) if spans else None
    return " ".join(text), secs


def main():
    ap = argparse.ArgumentParser(description="Measure a voice from transcripts.")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--lang", help="es-MX, en-US... (guessed without it)")
    a = ap.parse_args()
    texts, secs = zip(*(read(f) for f in a.files))
    text = " ".join(texts)
    words = L.words(text)
    if not words:
        print("no words found", file=sys.stderr)
        sys.exit(2)
    lg = L.resolve(a.lang, text)
    folded = L.fold(text)
    print(f"\n  VOICEPRINT  [{lg}]  {len(words)} words")
    if all(secs) and sum(secs):
        print(f"    pace       {round(len(words) / (sum(secs) / 60))} words a minute, pauses included")
    else:
        print("    pace       not measured - no timings")
    sents = [s for s in re.split(r"(?<=[.!?])\s+", text) if re.search(r"\w", s)]
    if len(re.findall(r"[.!?]", text)) >= len(words) / 40:
        print(f"    sentences  median {statistics.median(len(L.words(s)) for s in sents):.0f} words")
    else:
        print("    sentences  not measured - barely punctuated")
    fill = {f: len(re.findall(r"\b" + f + r"\b", folded)) for f in FILLERS[lg]}
    print("    fillers    " + (", ".join(f"{k} {v}" for k, v in sorted(fill.items(), key=lambda x: -x[1]) if v) or "none"))
    addr = {k: len(re.findall(v, folded)) for k, v in ADDRESS[lg].items()}
    print("    address    " + (", ".join(f"{k} {v}" for k, v in addr.items() if v) or "nobody addressed directly"))
    low = [w.lower() for w in words]
    grams = collections.Counter(" ".join(low[i:i + n]) for n in (2, 3, 4) for i in range(len(low) - n + 1)
                                if not all(L.fold(w) in STOP[lg] for w in low[i:i + n]))
    top = [(g, c) for g, c in grams.most_common() if c >= 3 and g not in FILLERS[lg]][:12]
    print("    repeats    " + (" | ".join(f"{g} ({c})" for g, c in top) or "nothing three times"))
    if len(words) < 300:
        print(f"    only {len(words)} words - record more before trusting this")
    print()


if __name__ == "__main__":
    main()
