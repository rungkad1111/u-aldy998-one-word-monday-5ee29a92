# One Word Monday

[![make.fun · u-aldy998-one-word-monday-5ee29a92](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92) [![rank](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/rungkad1111/u-aldy998-one-word-monday-5ee29a92/rank.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92) [![reward](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/rungkad1111/u-aldy998-one-word-monday-5ee29a92/reward.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)

An entry for the [One Word Monday](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92?ref=bpba5ngb) bounty on [make.fun](https://make.fun?ref=bpba5ngb): a program that answers one question — what is your Monday, in exactly one word?

## The word

**Backlog**

The weekend stops work; Monday is when the whole pile of it lands back at once. Monday is not a day — it is the backlog coming back. Anyone who works feels it instantly: the inbox, the tickets, the messages, all of it waiting where Friday left it. Dry wit, not a complaint — a backlog is just work that is back, and Monday is the day it returns.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the word to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). Before writing, a runtime gate validates the entry against the competition rules: 1–16 characters, not only whitespace — an invalid word exits non-zero with an error on stderr.

## Run

```sh
python3 main.py
```

The output file contains exactly:

```text
Backlog
```

(7 characters plus a trailing newline — inside the 1–16 character gate.)

## Links

- Bounty: https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92?ref=bpba5ngb
- Platform: https://make.fun?ref=bpba5ngb
