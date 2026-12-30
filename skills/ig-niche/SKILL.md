---
name: ig-niche
description: >-
  Choose the niche, then the sub-niche, for an Instagram account that does not
  exist yet, checked against whether small accounts are still breaking out. Use
  for "what should my account be about", "pick a niche", "is this niche
  saturated". En español: "qué nicho elijo", "de qué hago mi cuenta", "busca un
  subnicho", "está saturado este nicho".
---

# ig-niche

## This account

One project folder is one Instagram account. Everything about it lives in that
folder's `.claude/instagram/`. Never read or write those files in the home
directory or in another account's folder. Write everything the account will
publish in the `Language` recorded in `account.md`.

A niche is a topic you can make a hundred reels about, for a person who is
already looking for it, where small accounts are still breaking out. "Finance"
is a category; "personal finance for freelancers" is a niche.

Read `account.md` first (create it with `../ig-launch/scaffold.py` if missing).
Never invent a number, a result or a source.

## 1. Interview, in one message

1. What could you make a hundred posts about? Three to five ideas.
2. What do you know, do or have access to that most people do not?
3. On camera, voice only, or no voice? How many hours a week, honestly?
4. Which language and which country?
5. What is the account for: selling something, clients, income, or enjoyment?

Write `Language:` (es-MX, en-US...) and `Format:` (camera, voice, faceless).

## 2. Candidates

At most five, each written as **topic for a person**, scored 1 to 5 with a
reason: stamina (draft twenty post ideas), edge (why them), demand (people
asking about it), money (it pays the way answer 5 needs). Hours are a gate: a
niche that does not fit them is out.

## 3. Room, measured on the top three

Instagram has no public listing to download, so the data is collected by hand:
the user browses six to ten accounts per candidate, **including small ones**,
or pastes screenshots. Never scrape, never ask for a password, and follow the
rules in `/ig-viral`. One tab-separated file per candidate in
`.claude/instagram/research/niche/<candidate>.tsv`:

```
account	followers	median	views	days	hook
@someone	8200	900	14000	20	nobody tells you ...
```

`median` is that account's typical recent views, `days` how old the reel is.
Six to twelve recent reels per account.

```bash
python3 room.py .claude/instagram/research/niche/
```

Read the verdicts as evidence about the accounts collected, not a market size.

## 4. Pick, then narrow

Recommend ONE niche and name the runner-up. Then narrow it on one or two axes
(who, when, how, format). Check the sub-niche can widen back without a rename,
and draft its first ten post ideas. Write `## Niche` and `## Sub-niche` with
the date the data was collected and what was ruled out. Next: `/ig-refs`.

## The gate

Nothing here posts, follows or signs up for anything. The user does that. End
with what to do next and the question: **ship it, or change it?**
