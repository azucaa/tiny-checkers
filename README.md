# tiny-checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/azucaa/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/azucaa/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python for the make.fun
bounty [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201):
8x8 English draughts against a ladder of house engines, up to 24 games
a trial, rated by Elo on the house ladder's calibrated scale.

## How it plays

`main.py` is the whole engine (Python 3.13, standard library only). It
talks to the env at `MAKEFUN_ENV_URL`: `POST /game` serves each game and
`POST /move` plays one of the position's legal moves until the env
answers `done`.

Inside, the board is the 32 dark squares. A negamax alpha-beta search
with iterative deepening runs under a fixed 10,000-node budget per move
(never a clock, so replays match move for move). Captures are searched
past the depth limit until the position is quiet, moves are ordered by
capture value, crowning and the transposition table's best move, and a
transposition table caches positions within each move's search. The
evaluation scores material (man 100, king 200), advancement, centre
control, promotion-race and back-rank terms. A position with one legal
move is played at once, and if the env ever refuses a move the driver
falls back to the next legal move instead of dying.

## Local results

On the kit's practice trials the engine finished all 24 games both
times: trial 0 scored 10 wins, 9 draws, 5 losses and trial 1 scored
6 wins, 12 draws, 6 losses, each using about 125 of the 360 seconds
of trial clock. The ladder starts it against depth-8 (rated 1235)
and adapts each next level to its results.
