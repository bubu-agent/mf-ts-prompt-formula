# One-Shot TypeScript Prompt Formula — candidates

Judge rewards: a reusable prompt formula for an AI coding agent to ship a
clean, zero-bug TypeScript app in one shot — concrete constraints (strict
typing, error handling, tests, build+lint gate), a verification loop with
proof, placeholders for reuse, clarity and economy.

## Candidates

1. **PICK (580 chars):** "Build [APP] in TypeScript: strict mode, no any, no ts-ignore; every function typed, every error handled with a typed Result, no silent catches. Structure src/ with one module per concern, no file over 200 lines. First list the acceptance criteria as a checklist. Write a failing test for each feature, then the feature. Then run npm run build, npm run lint and npm test — all three must pass with zero warnings. If any gate fails, fix it and re-run all three; never loosen a rule to pass. Finish by printing the checklist with each item marked PASS and the exact commands you ran."
2. (280) "Build [APP] in TypeScript with strict mode and no any. Type every function, handle every error, test every feature before shipping. Run build, lint and tests; fix failures, never weaken rules. Show proof: the passing commands and a checklist with every item PASS."
3. (712) "Build [APP] in TypeScript. Step 1: define the data model as strict interfaces in src/types.ts, no any anywhere. Step 2: implement one module per concern under src/, each under 200 lines, pure functions where possible. Step 3: every fallible operation returns a typed Result; no try/catch that swallows errors. Step 4: write a failing test per feature, then the feature, until npm test is green. Step 5: run npm run build, npm run lint, npm test — zero warnings allowed. If a gate fails, fix the code, never the gate. Step 6: print the acceptance checklist with PASS beside every item plus the exact commands run."

## Why #1

#1 covers every judge criterion in one pasteable block: strict typing with
named escape hatches banned, typed error handling, a file-size structure
rule, test-first discipline, the three-gate verification loop (build + lint
+ test, zero warnings), the anti-loosening rule, and proof (checklist +
commands) — with the [APP] placeholder making it reusable across projects.
#2 is too vague (no structure rule, no proof detail); #3 is thorough but
spends words on a numbered walkthrough a developer must decode first.
