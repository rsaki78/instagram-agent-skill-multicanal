---
name: ig-voice
description: >-
  Build the account's voice.md and style.md - how the person actually sounds,
  measured from them talking, and how the account is made: formats, cadence,
  pillars. Works with no posts yet. Use for "write my voice.md", "define my
  style", after /ig-name. En español: "define mi voz", "escribe mi voice.md", "mi
  estilo".
---

# ig-voice

## This account

One project folder is one Instagram account. Everything about it lives in that
folder's `.claude/instagram/`. Never read or write those files in the home
directory or in another account's folder. Write everything the account will
publish in the `Language` recorded in `account.md`.

If `voice.md` is already filled in, ask before changing it.

## voice.md - measured, then interviewed

Best source first: their own videos; any unscripted speech (voice notes are
fine); a **voice test** of two recordings of two minutes each (explain one of
the ten post ideas to a friend, and tell a story of something that went wrong);
their writing as a last resort, saying so in the file. Get a transcript (.srt,
.vtt or .txt) from the phone's dictation or any transcriber.

```bash
python3 voiceprint.py take1.srt take2.txt --lang es-MX
```

Under 300 words, get more. Keep the repeated phrases that are theirs; fillers
are for the edit to cut, never for a script. Then ask what a transcript cannot
show: words they would never say, claims they will not make, who they talk to.

Write it with the sections of `../ig-reel/templates/voice.md`, plus
`## Measured` with the numbers, source and date. For a faceless account with a
designed voice, write it as a casting brief instead.

## style.md

`.claude/instagram/style.md`: formats (reels, carousels, stories) and length;
posts per week that fit the hours, fewer than they want; three or four content
pillars, each with one idea from the ten; cover and caption rules; what the
account does not do. No invented benchmarks: after thirty posts the baseline is
the account's own median. Next: `/ig-brand`.

## The gate

Nothing here posts, follows or signs up for anything. The user does that. End
with what to do next and the question: **ship it, or change it?**
