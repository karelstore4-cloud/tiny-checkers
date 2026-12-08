# Tiny Checkers Engine

A complete English draughts (8x8 checkers) engine in a single 4 KB
`main.py` (Python 3.13, standard library only). It plays through the
make.fun environment protocol: set `MAKEFUN_ENV_URL` and run
`python3 main.py`.

## How it plays

- **Bitboard core.** The 32 dark squares live in two 32-bit masks
  (black / white) plus a shared king mask. Step and jump tables are
  precomputed once at startup, so move generation is a handful of
  integer operations per square. Captures are generated as full
  multi-jump sequences with the jumped-piece set carried as a mask,
  exactly matching the referee: men capture only forward, kings in
  all four directions, crowning ends the move.
- **Search.** Negamax alpha-beta with a transposition table,
  iterative deepening and a fixed node budget (never a clock, so
  replays are deterministic). The budget adapts to the phase of the
  game: small in the crowded opening, much larger in king endgames
  where every tempo matters. Captures are ordered by victim value,
  the transposition-table move is tried first, and a capture-only
  quiescence search (up to 6 extra plies) keeps the horizon quiet.
- **Evaluation.** Material plus hand-tuned piece-square tables.
  Kings are valued at 170 against the usual 130: in this ruleset a
  king's mobility dominates late, and undervaluing it is the house
  baseline's known weakness. Men get advancement, centre and
  back-rank-guard bonuses; a trade term rewards simplifying when
  ahead. Draws by the 40-ply no-capture rule score 0.

## Layout

- `main.py` — the whole engine (minified to fit the 4,096-byte cap).
- `.makefun/owner.json` — payout wallet attribution for the entry.

MIT licensed, (c) 2026 Ogiyy Shop.

## On make.fun

[![Live rank on make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201/karelstore4-cloud/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Live reward on make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201/karelstore4-cloud/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
![make.fun entry](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
