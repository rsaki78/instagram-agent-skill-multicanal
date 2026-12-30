---
name: ig-brand
description: >-
  Design an Instagram account's look - palette, typeface, profile photo or logo,
  highlight covers and feed covers - as prompts for any image generator, and
  preview them where Instagram shows them. Use for "make my logo", "profile
  picture", "highlight covers", "brand colours", after /ig-voice. En español:
  "hazme el logo", "foto de perfil", "portadas de destacadas", "colores de mi
  cuenta".
---

# ig-brand

## This account

One project folder is one Instagram account. Everything about it lives in that
folder's `.claude/instagram/`. Never read or write those files in the home
directory or in another account's folder. Write everything the account will
publish in the `Language` recorded in `account.md`.

Needs `## Name and handle`. Ask: **is the user's face the brand?** If yes, the
profile photo is a photo, tight crop on a plain brand-colour background, and
you say how to shoot it. Never generate or alter a picture of their face.

## Directions first

Two or three: match the niche, or stand out from the references. Each with three
or four hex colours, one Google Font, a logo idea in a line and a mood.

```bash
python3 brandkit.py --name "Name" --handle handle --palette "#0F172A,#F59E0B,#F8FAFC" \
    --font "Poppins" --highlights "Start,Results,FAQ" --out .claude/instagram/brand/
python3 brandkit.py ... --logo logo.png --covers cover1.png cover2.png cover3.png
```

It writes `preview.html` (profile header, avatar down to comment size on light
and dark, highlights, a 3x3 grid), `cover-template.svg` (1080x1350) and one
`highlight-*.svg` per name. Pairs under 3:1 contrast never carry text.

## The logo

One symbol or one or two letters, never the full name; inside the circle;
readable at 32 pixels; works on light and dark.

## Prompts

Write `.claude/instagram/brand/prompts.md`, two per asset: subject, style,
composition, colours by hex and name, square, centred, "no text, no watermark"
unless the generator renders text well. The user generates the images, drops
them in `brand/`, and you re-run the preview.

## Write

`## Brand` in `account.md`: direction, palette, typeface, file paths, date; add
the cover rules to `style.md`. `locked` once uploaded. Next: `/ig-profile`.

## The gate

Nothing here posts, follows or signs up for anything. The user does that. End
with what to do next and the question: **ship it, or change it?**
