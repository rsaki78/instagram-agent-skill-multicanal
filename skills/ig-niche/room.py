#!/usr/bin/env python3
"""room.py - are small accounts still breaking out in each candidate niche?

    python3 room.py research/niche/
    python3 room.py research/niche/ --small 20000 --min 3.0 --days 90 --json

One .tsv per candidate, with a header: account, followers, median, views, days,
hook. `median` is that account's typical views; without it the median of the
rows collected for the account is used, which needs 4 rows. The verdict is a
heuristic about what you collected, not a market size.
"""
import argparse
import csv
import json
import pathlib
import re
import statistics
import sys

sys.stdout.reconfigure(encoding="utf-8")


def num(value):
    """"8,200" -> 8200, "14.5k" -> 14500, "1,2 M" -> 1200000."""
    t = (value or "").strip().lower().replace(" ", "")
    m = re.match(r"^([\d.,]+)(k|m|mil)?$", t)
    if not m:
        return None
    n, unit = m.groups()
    if unit:
        return int(float(n.replace(",", ".")) * (1_000_000 if unit == "m" else 1000))
    return int(re.sub(r"[.,]", "", n))


def measure(path, small, lo, days):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))
    accounts = {}
    for r in rows:
        r = {(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k}
        if r.get("account") and num(r.get("views")):
            accounts.setdefault(r["account"].lower(), []).append(r)
    n = dict(niche=path.stem, accounts=0, small=0, small_breaking=0, outliers=0,
             recent_small=0, skipped=0, examples=[])
    for name, items in accounts.items():
        median = next((num(r.get("median")) for r in items if num(r.get("median"))), None)
        if not median:
            if len(items) < 4:
                n["skipped"] += 1
                continue
            median = statistics.median(num(r["views"]) for r in items)
        followers = next((num(r.get("followers")) for r in items if num(r.get("followers"))), None)
        is_small = followers is not None and followers < small
        hits = [r for r in items if num(r["views"]) / median >= lo]
        n["accounts"] += 1
        n["small"] += is_small
        n["outliers"] += len(hits)
        if is_small and hits:
            n["small_breaking"] += 1
            n["recent_small"] += sum(1 for r in hits
                                     if num(r.get("days")) is not None and num(r["days"]) <= days)
        n["examples"] += [(round(num(r["views"]) / median, 1), followers, name, r.get("hook", ""))
                          for r in hits]
    n["examples"] = sorted(n["examples"], key=lambda e: (e[1] or 10**12) / e[0])[:3]
    if n["accounts"] < 4:
        verdict = "too little collected"
    elif n["small"] == 0:
        verdict = "unknown - add small accounts"
    elif n["small_breaking"] >= 2 and n["recent_small"]:
        verdict = "open"
    elif n["small_breaking"]:
        verdict = "narrow door"
    else:
        verdict = "top-heavy" if n["outliers"] else "flat"
    n["verdict"] = verdict
    return n


def main():
    ap = argparse.ArgumentParser(description="Compare candidate niches.")
    ap.add_argument("path", help="folder of .tsv files, or one file")
    ap.add_argument("--small", type=int, default=20000, help="followers under this count as small")
    ap.add_argument("--min", type=float, default=3.0, help="outlier multiple")
    ap.add_argument("--days", type=int, default=90, help="what counts as recent")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    p = pathlib.Path(a.path)
    files = sorted(p.glob("*.tsv")) if p.is_dir() else [p] if p.is_file() else []
    if not files:
        print(f"no .tsv files in {p}", file=sys.stderr)
        sys.exit(2)
    out = [measure(f, a.small, a.min, a.days) for f in files]
    out.sort(key=lambda n: (-n["small_breaking"], -n["recent_small"]))
    if a.json:
        print(json.dumps(out, indent=1, ensure_ascii=False))
        return
    for n in out:
        print(f"\n  {n['niche']}  ->  {n['verdict'].upper()}")
        print(f"    {n['accounts']} accounts ({n['small']} small, {n['small_breaking']} breaking out), "
              f"{n['outliers']} outliers, {n['recent_small']} recent on small accounts")
        for mult, followers, name, hook in n["examples"]:
            print(f"      {mult:5.1f}x  {followers or '?':>9}  {name[:20]:<20} {hook[:50]}")
        if n["skipped"]:
            print(f"    skipped {n['skipped']} account(s) with no median and under 4 reels")
    print("\n  Evidence about the accounts you collected, not a market size.\n")


if __name__ == "__main__":
    main()
