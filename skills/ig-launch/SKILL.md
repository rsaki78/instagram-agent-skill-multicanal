---
name: ig-launch
description: >-
  Take an Instagram account from nothing to ready for its first post, one step
  at a time - niche, references, name and handle, voice and style, look, bio -
  picking up wherever it was left. Use for "start an Instagram account", "create
  my account from scratch", "where was I", "what's next". En español: "crear una
  cuenta desde cero", "empezar en Instagram", "qué sigue en mi cuenta", "dónde
  me quedé".
---

# ig-launch

## This account

One project folder is one Instagram account. Everything about it lives in that
folder's `.claude/instagram/`. Never read or write those files in the home
directory or in another account's folder. Write everything the account will
publish in the `Language` recorded in `account.md`.

Each decision is built on the one before it. A name chosen before the sub-niche
gets renamed; a logo designed before the name gets redesigned.

| # | step | skill | writes | locked when |
| --- | --- | --- | --- | --- |
| 1 | Niche and sub-niche | `/ig-niche` | `## Niche`, `## Sub-niche` | the user agrees the one-line statement |
| 2 | Reference accounts | `/ig-refs` | `## Reference accounts` | the user agrees the list |
| 3 | Name and handle | `/ig-name` | `## Name and handle` | the account exists with that handle |
| 4 | Voice and style | `/ig-voice` | `voice.md`, `style.md` | the user agrees both files |
| 5 | Look | `/ig-brand` | `brand/`, `## Brand` | the photo and highlight covers are uploaded |
| 6 | Bio and profile | `/ig-profile` | `## Profile` | bio, name field and link are in the app |

Status per section in `account.md`: `pending`, `unvalidated` (brought by the
user, not checked), `review` (something it depends on changed), `locked`.

## Every run

1. From the account's folder run `python3 <this skill's folder>/scaffold.py`.
   It creates what is missing in `.claude/instagram/` and overwrites nothing.
2. Read `account.md` and say where they are: one line per step, then the next.
3. Run the next step by following its skill. ONE step per run unless asked:
   each ends with something the user has to decide or do.
4. Lock it only when the "locked when" column is true.

## What the user already has

A name they love, a logo a friend made. Record it as `unvalidated`, run that
step's checks on it anyway, say once what they find, and let the user decide.

## Going back

When a locked section changes, mark every later section that depends on it
`review` and say why. Never rewrite a later section silently.

## After step 6

Hand back the launch list: professional account switched on, photo and
highlights up, bio and link in, three posts ready before the first goes out.
Then `/ig-plan` for the first weeks and `/ig-reel` for the first video.

## The gate

Nothing here posts, follows or signs up for anything. The user does that. End
with what to do next and the question: **ship it, or change it?**
