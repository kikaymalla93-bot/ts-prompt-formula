# ts-prompt-formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/kikaymalla93-bot/ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/kikaymalla93-bot/ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula you paste to an AI coding agent to ship a clean,
zero-bug TypeScript app in one shot. Fill in the placeholders ({APP},
{STACK}, {FEATURES}, {CONSTRAINTS}, {SMOKE}), and the formula sets a senior
staff engineer role, bans the usual escape hatches (any, @ts-ignore,
non-null assertions, silent catches, invented APIs), demands explicit error
handling and tests, and forces the agent to run typecheck, lint, build and
tests plus a manual smoke test, then show proof before claiming shipped.

## Run

```sh
python3 main.py
```

This writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`).
