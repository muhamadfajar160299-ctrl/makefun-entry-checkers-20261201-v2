# Tiny Checkers Engine v2 — makefun-entry-checkers-20261201-v2

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/muhamadfajar160299-ctrl/makefun-entry-checkers-20261201-v2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/muhamadfajar160299-ctrl/makefun-entry-checkers-20261201-v2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny checkers engine in a single Python file under 4 KB, written for the make.fun competition "The strongest checkers engine in 4 KB of Python". It uses only the Python standard library, runs deterministically with no network access, no wall clock and no files outside the repository, and answers each position with a single move read from standard input and written to standard output.

The engine searches with negamax alpha-beta plus principal variation search, a transposition table, killer and history move ordering, and capture-only quiescence, under a fixed budget of 40,000 nodes per move. Its evaluation scores material with a man worth 100 and a king worth 200, adds piece-square terms for central squares and back-rank defence, and adds a win bonus; at the root it prefers captures when the position is level and no capture has happened for a while, so it does not drift into dull draws. The longest move observed in local grading took 812 milliseconds, far inside the 10-second limit.

Local grade on the competition practice trials (7 trials, kit level 82): mean Elo 1,233.7, above the house baseline of 1,160, with six of the seven trials beating the baseline. The engine wins about four games, draws about fifteen and loses five per trial against the house ladder.

---

<sub>Entered on [make.fun](https://make.fun/?ref=gt86z8ct&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
