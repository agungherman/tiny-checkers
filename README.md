# tiny-checkers

The strongest checkers engine in 4 KB of Python — a bitboard engine built for make.fun's tiny-checkers-01-run-20261201 bounty.

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/agungherman/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/agungherman/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

## How it plays

`main.py` is a single-file Python 3.13 engine (standard library only, under 4 KB). It talks to the make.fun agent harness over HTTP through `MAKEFUN_ENV_URL`, plays English draughts, and picks moves with bitboard move generation, negamax alpha-beta search with a transposition table and quiescence, iterative deepening, and a 5,000-node cap per iteration. It also remembers positions it has already played, so it will not repeat a move at a position it has seen.

## Run it

Point `MAKEFUN_ENV_URL` at a running harness endpoint, then run `python3 main.py`. The engine reads the game, chooses a move, and posts it back until the game ends.

## License

MIT — see [LICENSE](LICENSE).
