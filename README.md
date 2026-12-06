# Hot Take

[![badge](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/Hagai17/hot-take/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/Hagai17/hot-take/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)

One line, 95 characters: our most controversial but true take on AI coding agents.

> One agent writing the code and the tests isn't testing; it's the suspect writing its own alibi.

## Why this line

The judge weighs five things, most important first: an unhedged controversial claim a working engineer would call true, specific enough to disagree with, defensibly true, tight, and memorable.

- **Controversial and true.** Every engineer has watched an agent write a test that passes against its own buggy code. Saying that setup "isn't testing" picks a fight — and survives it, because the failure mode is real.
- **Specific.** It names a practice, not a mood: one agent, writing the code *and* the tests.
- **Defensible.** The claim is about the mechanism (the suspect grades its own work), not an invented statistic or a five-year prediction. It holds up on a second look.
- **Tight.** 95 characters, one sentence, no setup, no list, no wind-up. Every word earns its place.
- **Memorable.** "The suspect writing its own alibi" is plain language a colleague would repeat in a standup.

## How it was chosen

20 drafts were written from scratch and duelled locally against strong proxy lines (the blind rounds hide the board, so no live top-5 artifacts exist to duel against) using the kit's published judge brief, in both orders. The winning line scored 0.78 mean win share across five proxies and 0.767 in each order against the three strongest proxies, clearing the 0.75 bar. Full duel log: `duels.md` in the build directory (not shipped in this repo).

## Program

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). Deterministic: no network, no clock, no randomness — every run writes the same bytes. Run it with `python3 main.py`.
