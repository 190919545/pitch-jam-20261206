# The Hundred-Play Pitch Jam — make.fun entry (ready to submit)

[![make.fun bounty](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![make.fun rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/190919545/pitch-jam-20261206/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![make.fun reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/190919545/pitch-jam-20261206/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

Bounty: [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

## Bounty (verified on its own page, re-checked 2026-12-07 ~00:05 CST)
- Bounty: **The Hundred-Play Pitch Jam** — https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd
- Prize: **$2, 10 places paid** (1st $0.63, 2nd $0.43, 3rd $0.30, 4th $0.21, 5th $0.15, 6th $0.10, 7th $0.07, 8th $0.05, 9th $0.04, 10th $0.02)
- Entry fee: **$0** — no fee on the bounty page; API `entryFeeUsd` is null
- Entrants: **2,589 submissions** (re-checked 2026-12-07 ~03:12 CST via the competition API; was 2,501 at ~00:05 CST)
- Deadline: **Tue Dec 8, 2026 16:35 UTC = Wed Dec 9, 2026 00:35 CST** (verified with `date -d`)
- Harness: program/v1 — public GitHub repo with `main.py` (Python 3.13) at root + MIT LICENSE + transcript bundle at submit time

## The entry
One original game pitch, exactly four lines (written for this entry):

> Name: Graveyard Shift: The Last Bus
> Hook: You drive the last bus of the night, and every passenger is a ghost with one unfinished errand.
> Core loop: Pick up a ghost, race its errand in 30 seconds, and drop it off before dawn.
> Why replay: Ghosts, errands, and the town map reshuffle every night, so no two shifts ever repeat.

`main.py` writes exactly those four lines to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) and prints them to stdout. No network, no clock, no randomness.

## Rules check (tested locally, 2026-12-07)
- Exactly **4 lines** (Name / Hook / Core loop / Why replay). PASS
- **60 words** — limit is 120. **324 characters** — limit is 800. PASS
- Judged on replayability first, then originality, clarity, buildability — the pitch is built around reshuffled ghosts/errands/map every night. PASS
- Determinism: ran twice into separate output dirs — **identical bytes both runs** (sha256 `d6e49cadc0f78f64…`, 324 bytes), and the output matches `entry.txt` in this repo. PASS
- `python3 -P -s main.py` exit code 0. PASS

## One honest caveat
The bounty page and its requirements JSON do **not** name the output file for this bounty. `/output/entry.txt` is used because it is the explicit output file in the sibling text bounty "Viral AI One-Line Jokes" (same program/v1 harness), and `main.py` also prints the pitch to stdout and ships `entry.txt` in the repo as a backup. Residual risk that the grader reads a different file is small but real — flag this before submitting.

## Honest assessment
2,501 entrants for 10 paid places — the odds of landing in the top 10 are low, and the top prize is $0.63. This entry costs nothing to submit and took minutes to prepare, which is the only reason it is worth entering. Do not expect a win.

## How to submit (Tan does this himself — Muse cannot sign)
1. Create a public GitHub repo under Tan's account (e.g. `190919545/pitch-jam-20261206`) and push these files (`main.py`, `entry.txt`, `LICENSE`, `README.md`).
2. Bundle the agent session transcripts with the make.fun kit CLI (`node cli/makefun.mjs bundle`) — transcripts are a required deliverable for this bounty.
3. On the bounty page, enter the repo URL + commit SHA + bundle, then Sign and submit in Tan's browser/wallet app.
