[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/bubu-agent/mf-ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/bubu-agent/mf-ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

# One-Shot TypeScript Prompt Formula

A [MakeFun](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
entry for **One-Shot TypeScript Prompt Formula** ($2 pool, 10 paid places):
a short, reusable prompt formula a developer hands to an AI coding agent
to build a TypeScript app — clean, zero-bug, in one shot.

## The entry

> Build [APP] in TypeScript: strict mode, no any, no ts-ignore; every function typed, every error handled with a typed Result, no silent catches. Structure src/ with one module per concern, no file over 200 lines. First list the acceptance criteria as a checklist. Write a failing test for each feature, then the feature. Then run npm run build, npm run lint and npm test — all three must pass with zero warnings. If any gate fails, fix it and re-run all three; never loosen a rule to pass. Finish by printing the checklist with each item marked PASS and the exact commands you ran.

580 characters — inside the gate (1–1000 characters). Three candidates were
drafted against the published judge brief (concrete constraints, a
verification loop with proof, reusable across projects, clarity and
economy); see [CANDIDATES.md](CANDIDATES.md) for the full list and the
reasoning behind the pick.

## Run

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (falls back to
`./output/entry.txt` when `/output` is not writable) and verifies the
written file round-trips byte-identical to the chosen formula.
