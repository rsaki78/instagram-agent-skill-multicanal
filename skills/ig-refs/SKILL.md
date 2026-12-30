---
name: ig-refs
description: >-
  Find the reference accounts for a new or young Instagram account - the big ones
  that define the format, the peers growing at your size and the adjacent ones -
  and say what to take from each. Use for "accounts like mine", "who should I
  study", "competitors". En español: "cuentas de referencia", "cuentas como la
  mía", "a quién estudio".
---

# ig-refs

## This account

One project folder is one Instagram account. Everything about it lives in that
folder's `.claude/instagram/`. Never read or write those files in the home
directory or in another account's folder. Write everything the account will
publish in the `Language` recorded in `account.md`.

Needs `## Sub-niche` in `account.md`. Six to ten accounts in three kinds:

- **Aspirational, 1 or 2.** Take the packaging, not their cadence or budget.
- **Peers, 3 to 5.** Small accounts that broke out recently. The most useful.
- **Adjacent, 1 to 3.** Same viewer, other topic, or same format, other niche.

Start from the accounts collected by `/ig-niche` and ask which ones the user
already watches. Collect as in `/ig-viral` (by hand, never scraping) into
`.claude/instagram/research/refs.tsv`, then:

```bash
python3 ../ig-viral/swipe.py .claude/instagram/research/refs.tsv --out .claude/instagram/swipe.md
```

(Paths to the script are relative to this skill; run it from the account folder.)

For each account: handle, kind, size, best outlier with its multiple, one
specific thing to **take** ("covers always carry the price") and one to
**leave**. Then what the peers share, and the visual conventions (face or logo,
colours, cover style) for `/ig-brand`. Write `## Reference accounts` with the
date. Next: `/ig-name`.

## The gate

Nothing here posts, follows or signs up for anything. The user does that. End
with what to do next and the question: **ship it, or change it?**
