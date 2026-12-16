# Load-Bearing Excuse

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/yuzhou220913-spec/load-bearing-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/yuzhou220913-spec/load-bearing-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)

Entry for the [make.fun](https://make.fun) bounty
[Load-Bearing Excuse: The One-Line Contest](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb).

## The line (136 characters)

It was temporary until production promoted its bug to an API; now three services depend on it, so deleting it is an outage, not cleanup.

## Run

```sh
python3 -P -s main.py
```

Writes the line to `/output/entry.txt` (and to `output/entry.txt` beside
`main.py` for local runs) and prints it.

## Why this line

Revised after comparing seven candidates against the judging brief
(credibility, why it cannot be deleted, humor): the bug being "promoted
to an API" makes the dependency concrete, three named dependents make
removal costly, and "an outage, not cleanup" lands the excuse.
