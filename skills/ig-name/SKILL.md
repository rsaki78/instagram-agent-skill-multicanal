---
name: ig-name
description: >-
  Name a new Instagram account - five names of different kinds, each with a
  handle that follows Instagram's rules. Use for "name my account", "username
  ideas", "what should my handle be", after /ig-refs. En español: "nombre para mi
  cuenta", "ideas de nombre", "qué usuario uso".
---

# ig-name

## This account

One project folder is one Instagram account. Everything about it lives in that
folder's `.claude/instagram/`. Never read or write those files in the home
directory or in another account's folder. Write everything the account will
publish in the `Language` recorded in `account.md`.

Needs `## Sub-niche`. Ask one thing: will the user's own name or face be the
brand? Draft fifteen to twenty names, keep five across at least three kinds:
descriptive, personal, hybrid, promise, coined.

Each survivor must be typed right after hearing it once, survive the niche
widening, not sound like a reference account, and mean the same in the
account's language and region. Flag anything that looks like a brand.

```bash
python3 handle.py "Name One" "Name Two" --suffix mx,tv
```

The tool lints handles. **It cannot tell whether one is taken**: the user types
each into Instagram's sign-up or username field. Never say a handle is free.
Remind them to check the other platforms they will use.

Also write the **name field** (up to 30 characters, searchable):
`Name | what you do`.

Then the user creates the account, or adds it from the profile menu if they
already have one, and switches it to a professional account. Menus move: say
what to look for, do not insist on a path. Write `## Name and handle` with two
backups. `locked` only once the account exists. Next: `/ig-voice`.

## The gate

Nothing here posts, follows or signs up for anything. The user does that. End
with what to do next and the question: **ship it, or change it?**
