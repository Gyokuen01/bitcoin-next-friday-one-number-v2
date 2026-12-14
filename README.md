[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Gyokuen01/bitcoin-next-friday-one-number-v2/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Gyokuen01/bitcoin-next-friday-one-number-v2/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

# Bitcoin Next Friday: One Number, One Reason — v2

One line, one exact Bitcoin USD price for Friday 18 December 2026,
one reason:

> Bitcoin $48,150 on Friday Dec 18: $571M of ETF inflow and the
> first green week after nine red lift BTC off $45.7K support,
> but the Dec 9-10 rejection at $50.4K caps triple-witching upside.

Expected range: **$45,800 – $49,800**. The full data snapshot,
scenario weights, and invalidation levels are in
[PREDICTION.md](PREDICTION.md).

## Why this number

Written Monday 14 December 2026 with spot near $46,750, down about
2.2% on the day. Bitcoin had just closed its first green week
($47,601 on 13 Dec, +2.53%) after nine red weeks, US spot ETFs
took in $570.9M in the week to 11 Dec after six weeks of
outflows, and spot buyers absorbed the early-December washout.
Against that bid stands a hard ceiling: the 9 Dec spike to
$51,100 closed at $50,433 and was fully reversed on 10 Dec
($46,920), price remains below the $52,997 20-day average and
the $51,570 realized price, and Friday 18 Dec brings triple
witching with PPI (15 Dec), retail sales (16 Dec) and the ECB
(17 Dec) in between. Base-building with a ceiling — above the
$45.7K support shelf, below $50,000 — is the honest shape of
this week, and $48,150 is its middle.

## Run

```sh
python3 main.py
```

Standard library only, deterministic, no network. Prints the
entry line and writes it to `/output/entry.txt` when that
directory exists (otherwise `./entry.txt`). The line is 188
characters, inside a 280-character gate, and repeated runs are
byte-identical.

## Files

- `main.py` — the entry program; the call, its range, and its
  reasoning in one deterministic file.
- `PREDICTION.md` — data table, six-part reasoning, scenario
  probabilities, and what would prove the call wrong.
