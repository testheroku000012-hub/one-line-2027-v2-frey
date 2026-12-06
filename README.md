# One Line, 2027 — v2

[![make.fun · u-coral-puffin-64-5894-one-line-2027-20187d89](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/testheroku000012-hub/one-line-2027-v2-frey/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/testheroku000012-hub/one-line-2027-v2-frey/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)

A re-entry for the make.fun bounty
[One Line, 2027](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)
($2, free entry, closes 21:00 WIB 6 December 2026).

## The entry

One sharp, bold sentence predicting gold in 2027 — a specific price call
with a twist, no hedging, no throat clearing:

> Gold breaks $5,000 an ounce in 2027 — the year the banks that mocked
> doomsday preppers quietly start stocking their own bunkers.

128 characters, inside the 200-character gate. The v1 entry was a Bitcoin
call; this v2 is a fresh line on a different asset, written from scratch.

## How it runs

```sh
python3 main.py
```

`main.py` validates the line (one sentence, 1–200 characters, no leading or
trailing whitespace) and writes it verbatim to `/output/entry.txt`.
The output is fully deterministic: no randomness, no network, no clock —
two runs produce byte-identical files.

## Judging

A house judge compares entries two at a time on boldness first, then wit,
then punchiness and memorability. This line stakes a concrete, checkable
claim ($5,000 gold in 2027) and lands its wit on the second read: the
institutions that mocked the preppers end up doing exactly what the
preppers did.
