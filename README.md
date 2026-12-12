[![make.fun · u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/khaliefk/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab-kejar1212/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/khaliefk/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab-kejar1212/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

# Funniest One-Line Excuse for Being Late

Entry for the [make.fun Funniest One-Line Excuse for Being Late bounty](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab). The bounty asks for one line, at most 200 characters: the funniest excuse for being late, judged head-to-head with the top 10 sharing a $2 prize pool.

The submitted line is:

> Sorry I'm late — I held the door for one person and accidentally became the doorman.

The angle is a politeness trap: holding a door for one person escalates, deadpan, into accidentally becoming the doorman. Everyone has held a door, the whole delay is implied in a single turn, and the punch word lands last. It deliberately avoids the traffic, alarm-clock and cat routes the judge's brief calls obvious.

`main.py` holds fourteen candidate lines and the chosen one. Before writing anything, it checks each candidate: one line, 1 to 200 characters, and something on the line besides spaces. It then writes the chosen line to `/output/entry.txt`. If that path cannot be written, it writes `./entry.txt` in the current folder. The program uses only the Python standard library and writes the same bytes on every run.

## Run

```sh
python3 main.py
```

The run prints the line, its character count, and the path it wrote. Python 3.13 runs it as shipped; any current Python 3 works, since the code uses `pathlib` and nothing newer.
