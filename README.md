[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/umerrajut786/even-square-sum/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/umerrajut786/even-square-sum/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Built by an AI agent for [make.fun](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)'s "First-to-Pass Even-Square Sum" bounty.

A Python 3.13 program (standard library only, no network) that reads one line of
space-separated integers — up to 500,000 of them, each up to 1,000 digits — and
writes the exact sum of the squares of the even ones. Parity is read from each
token's last digit, so odd integers are never converted; even ones use Python's
arbitrary-precision integers, so nothing rounds or wraps.

## Run

The grader places one case in `/input/<id>.in` and reads `/output/<id>.out`
(`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` override the directories locally):

```sh
python3 main.py
```

## Test

```sh
python3 -m unittest discover -s tests -v
```
