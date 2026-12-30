#!/usr/bin/env python3
"""brandkit.py - preview an account's look and write cover templates.

    python3 brandkit.py --name "Name" --handle handle --palette "#0F172A,#F59E0B,#F8FAFC" \
        --font "Poppins" --highlights "Start,Results" --out .claude/instagram/brand/
    python3 brandkit.py ... --logo logo.png --covers a.png b.png c.png

Writes preview.html, cover-template.svg (1080x1350) and highlight-<name>.svg.
The sizes on screen and the grid crop are approximations of the app, which
changes them: confirm on a phone after uploading.
"""
import argparse
import base64
import html
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}


def lum(hexc):
    c = [int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    hi, low = sorted((lum(a), lum(b)), reverse=True)
    return round((hi + 0.05) / (low + 0.05), 2)


def text_on(bg, palette):
    return max(palette + ["#FFFFFF", "#000000"], key=lambda c: contrast(bg, c))


def svg(w, h, bg, fg, label, size, font):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<rect width="{w}" height="{h}" fill="{bg}"/><text x="{w // 2}" y="{h // 2}" dy="0.35em" '
            f'text-anchor="middle" font-size="{size}" font-weight="700" fill="{fg}" '
            f'font-family="{html.escape(font)}, sans-serif">{html.escape(label)}</text></svg>')


def uri(path):
    p = pathlib.Path(path)
    if not p.is_file() or p.suffix.lower() not in MIME:
        print(f"skipped {path}: not found, or not PNG, JPG or WEBP", file=sys.stderr)
        return None
    return f"data:{MIME[p.suffix.lower()]};base64," + base64.b64encode(p.read_bytes()).decode()


def inline(markup):
    return "data:image/svg+xml;base64," + base64.b64encode(markup.encode()).decode()


def main():
    ap = argparse.ArgumentParser(description="Preview an Instagram look.")
    ap.add_argument("--name", required=True)
    ap.add_argument("--handle", default="handle")
    ap.add_argument("--palette", default="#0F172A,#F59E0B,#F8FAFC")
    ap.add_argument("--font", default="Inter")
    ap.add_argument("--highlights", default="Start,About,FAQ")
    ap.add_argument("--logo")
    ap.add_argument("--covers", nargs="*", default=[])
    ap.add_argument("--out", default=".claude/instagram/brand")
    a = ap.parse_args()
    pal = [c.strip() for c in a.palette.split(",")]
    if not all(re.fullmatch(r"#[0-9a-fA-F]{6}", c) for c in pal):
        ap.error("palette must be hex colours like #0F172A,#F59E0B")
    bg, accent = pal[0], pal[1 % len(pal)]
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    words = a.name.split()
    initials = "".join(x[0] for x in words[:2]).upper() or "?"
    logo = (uri(a.logo) if a.logo else None) or inline(
        svg(1080, 1080, accent, text_on(accent, pal), initials, 420, a.font))
    (out / "cover-template.svg").write_text(
        svg(1080, 1350, bg, text_on(bg, pal), "SIX WORDS MAX", 96, a.font), encoding="utf-8")

    highlights = ""
    for label in [x.strip() for x in a.highlights.split(",") if x.strip()]:
        art = svg(1080, 1920, bg, text_on(bg, pal), label[:1].upper(), 300, a.font)
        slug = re.sub(r"\W+", "-", label.lower()).strip("-") or "cover"
        (out / f"highlight-{slug}.svg").write_text(art, encoding="utf-8")
        highlights += f'<figure><img class="hl" src="{inline(art)}"><figcaption>{html.escape(label)}</figcaption></figure>'

    covers = [u for u in (uri(c) for c in a.covers) if u]
    while len(covers) < 9:
        covers.append(inline(svg(1080, 1350, pal[len(covers) % 2], text_on(pal[len(covers) % 2], pal),
                                 f"Post {len(covers) + 1}", 130, a.font)))
    grid = "".join(f'<img class="post" src="{c}">' for c in covers[:9])
    sizes = "".join(f'<img class="av" src="{logo}" width="{s}" height="{s}" title="{s}px">' for s in (110, 56, 40, 32, 24))
    pairs = "".join(f"<li>{x} on {y}: {contrast(x, y)}" + ("" if contrast(x, y) >= 3 else " - not for text") + "</li>"
                    for i, x in enumerate(pal) for y in pal[i + 1:])
    font = a.font.replace(" ", "+")
    page = f"""<!doctype html><meta charset="utf-8"><title>{html.escape(a.name)}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={font}:wght@400;700&display=swap">
<style>body{{font:14px sans-serif;max-width:420px;margin:24px auto}} .av{{border-radius:50%;object-fit:cover;margin-right:12px}}
.row{{display:flex;align-items:center;flex-wrap:wrap;padding:12px}} .dark{{background:#000;color:#fff}}
.hl{{width:64px;height:64px;border-radius:50%;object-fit:cover;border:1px solid #888}} figure{{margin:0 12px 0 0;text-align:center}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:2px}} .post{{width:100%;aspect-ratio:3/4;object-fit:cover}}</style>
<div class="row"><img class="av" src="{logo}" width="86" height="86"><div><b>@{html.escape(a.handle)}</b><br>{html.escape(a.name)}</div></div>
<div class="row">{highlights}</div><div class="grid">{grid}</div>
<h3>Avatar, light and dark</h3><div class="row">{sizes}</div><div class="row dark">{sizes}</div>
<h3>Contrast</h3><ul>{pairs}</ul>"""
    (out / "preview.html").write_text(page, encoding="utf-8")
    print(f"wrote {out / 'preview.html'}, cover-template.svg and the highlight covers")


if __name__ == "__main__":
    main()
