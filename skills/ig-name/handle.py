#!/usr/bin/env python3
"""handle.py - turn names into Instagram handles and lint them.

    python3 handle.py "Finanzas Sin Jefe" "Ana Invierte" --suffix mx,tv

Instagram usernames: up to 30 characters; letters, numbers, periods and
underscores. No period at the start or end, and no two periods in a row. This
tool cannot tell whether a handle is taken: type it into Instagram to know.
"""
import argparse
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")


def words(name):
    plain = "".join(c for c in unicodedata.normalize("NFKD", name) if not unicodedata.combining(c))
    return [w for w in re.split(r"[^0-9a-zA-Z]+", plain.lower()) if w], plain != name


def variants(name, suffixes):
    ws, _ = words(name)
    if not ws:
        return []
    joined = "".join(ws)
    out = [joined] + [joined + s for s in suffixes]
    if len(ws) > 1:
        out += [".".join(ws), "_".join(ws)]
    return list(dict.fromkeys(out))


def lint(handle, name):
    errors, warns = [], []
    if len(handle) > 30:
        errors.append(f"{len(handle)} characters, the limit is 30")
    if not re.fullmatch(r"[a-z0-9._]+", handle):
        errors.append("only letters, numbers, periods and underscores")
    if handle.startswith(".") or handle.endswith(".") or ".." in handle:
        errors.append("periods cannot start, end or repeat")
    if len(handle) > 18:
        warns.append(f"{len(handle)} characters, long to say and type")
    ws, changed = words(name)
    if changed and any(ord(c) > 127 for c in name):
        warns.append("accents or ñ removed, check it still reads right")
    if any(a[-1] == b[0] for a, b in zip(ws, ws[1:])) and "".join(ws) in handle:
        warns.append("a letter doubles where two words join")
    if re.search(r"[._]", handle):
        warns.append("separator, nobody says it out loud")
    if re.search(r"\d{3,}", handle):
        warns.append("a run of numbers looks like a spare account")
    return errors, warns


def main():
    ap = argparse.ArgumentParser(description="Lint Instagram handles.")
    ap.add_argument("names", nargs="+")
    ap.add_argument("--suffix", default="", help="comma-separated, e.g. mx,tv")
    a = ap.parse_args()
    suffixes = [s for s in a.suffix.split(",") if s]
    for name in a.names:
        print(f"\n  {name}")
        for h in variants(name, suffixes):
            errors, warns = lint(h, name)
            print(f"    {'x' if errors else ' '} @{h:<32}{'; '.join(errors + warns)}")
    print("\n  Availability is NOT checked. Type each one into Instagram.\n")


if __name__ == "__main__":
    main()
