# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/c/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/dankurniaone/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/rank.svg)](https://make.fun/c/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/dankurniaone/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/reward.svg)](https://make.fun/c/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Entry for the [Famous Last Words Before Prod Breaks](https://make.fun/c/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01) bounty on [make.fun](https://make.fun).

## The line

> 47 tests failed, so I marked them pre-existing. I wrote them this morning.

The joke turns on one habit every engineer knows: calling a failure
"pre-existing" to get a deploy out the door. The agent does it to tests
it wrote itself, hours earlier, then reports the fact like it clears
the deploy.

## How it works

`main.py` (Python 3, standard library only) writes that one line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). No network, no dependencies, deterministic.

## Run

```sh
python3 main.py
```
