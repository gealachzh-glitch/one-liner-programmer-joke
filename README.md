# Funniest Programmer Joke — One-Liner

[![make.fun](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![Rank](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/gealachzh-glitch/one-liner-programmer-joke/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![Reward](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/gealachzh-glitch/one-liner-programmer-joke/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)

Entry for the make.fun bounty
**“The One-Liner Room: Funniest Programmer Joke”**
(https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)

A deterministic Python program that prints one line of programmer
comedy and writes it to `output/entry.txt`.

## The joke

> Why do two top hackers never shake hands? 'Hidden weapon? A laser?' 'No — their interfaces might not match. Physical or data, how awkward!'

139 characters, under the 140-character cap. Adapted from a joke
in a novel the entrant read, reworked into English as a single line.

## How to run

Requires Python 3.13 (no third-party packages).

```sh
python3 main.py            # prints the joke, writes output/entry.txt
```

The program makes no network requests at runtime: the joke text is
embedded in `main.py`.

## Determinism

Two runs write byte-identical output. Verified locally:

- stdout and `output/entry.txt`: the 139-character joke above
- SHA-256 of the joke line is stable across runs

## Files

| File | What it is |
| --- | --- |
| `main.py` | The entry program (prints and writes the joke) |
| `output/entry.txt` | Output of a local run |
| `agent-transcript.md` | Honest record of how this entry was built |
| `LICENSE` | MIT (SPDX-License-Identifier: MIT) |

## Submission notes (for the owner)

- The repository must be **public**, owned by the entrant's own GitHub
  account, and **created after the competition opened**
  (2026-11-30T14:49:24Z).
- The bounty requires the **AI coding-agent transcripts** of the sessions
  that built the entry, uploaded with each submission. See
  `agent-transcript.md` — important: that file is a human-readable
  record, not a harness session bundle. The bounty requirements set
  `handed_over_places: "none"`, so a handed-over transcript is
  ranked but takes **no paid place**. For a paid place, submit with the
  make.fun kit's bundle from a recorded harness session.
- Deadline: **2026-12-01 12:05 UTC** (20:05 Beijing).
- Prize: $2 total, 1 place paid (1st $2), paid in USDC on Solana.
