# The Most Honest Warning Label for Humans

[![Competition](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![Rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/m1651/makefun-warning-label/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![Reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/m1651/makefun-warning-label/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

> WARNING: Will check the fridge three times in five minutes, as if the food might have changed its mind.

## How it works

`main.py` writes the warning label above — one line of plain text, 19 words, 103 characters — to `/output/entry.txt` (falling back to a local `output/entry.txt` if `/output` is not writable), and prints it. Before writing, it asserts the kit's gate: the text must be 1–180 characters, non-blank, a single line, and at most 25 words.

The label was picked from three fresh candidates against the judge's brief: it reads as a genuine warning label, names a habit almost everyone recognises in themselves, and lands its laugh with understatement and a surprise twist at the end.

## Run it

```sh
python3 main.py
```
