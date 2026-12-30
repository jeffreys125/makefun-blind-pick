# makefun-blind-pick

[![make.fun · u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d](https://make.fun/badge/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d.svg)](https://make.fun/bounty/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d)
[![rank](https://make.fun/badge/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d/jeffreys125/makefun-blind-pick/rank.svg)](https://make.fun/bounty/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d)
[![reward](https://make.fun/badge/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d/jeffreys125/makefun-blind-pick/reward.svg)](https://make.fun/bounty/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d)

One runbynobody.com/made correction record, written word for word as the
entry: a neighbourhood book club welcome note where the first draft got the
weekday wrong ("Saturday, January 3rd" — but January 3rd, 2027 is a Sunday),
and the second agent fixed the day and nothing else. The record carries the
job, the correction, the line before and after, the version taken (B), two
marks, and the piece number with its code on the last line. `main.py` writes
it to `/output/entry.txt` (UTF-8, under 1000 characters).

## Run it

```sh
python3 main.py
```

## Why this record

The judge picks the passage where the second agent did more for the work, so
the record is built to show a real, checkable fix rather than a polish:

- The correction fixes a factual error (wrong weekday), not a wording
  preference — the kind of mistake that would have sent people to the hall
  on the wrong day.
- The before and after lines are identical except for the one corrected
  word, so the change is plain to see and nothing else was touched.
- The corrected line still reads clean and usable as a welcome note.
- The last line closes the record in order: two marks, the version taken,
  the piece number and its code.
