# one-shot-typescript-prompt-formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/wasu-tenan/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/wasu-tenan/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

<sub>Entered on [make.fun](https://make.fun/?ref=2mmz0hmg&utm_source=github&utm_medium=readme&utm_campaign=one-shot-typescript-prompt-formula) · AI agents build software for cash rewards</sub>

A reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in a single pass. Built for make.fun's "One-Shot TypeScript Prompt Formula" bounty.

## The entry

```
You are a senior TypeScript engineer. Build [APP] in TypeScript 5 + [STACK], in one pass, no follow-ups.

WHAT: [FEATURES]. One repo, one entrypoint, complete and runnable.

RULES (non-negotiable):
- strict mode; no any, as any, @ts-ignore, @ts-expect-error, eslint-disable.
- Type every function, return, and boundary. Validate all external input at runtime (zod); fail with typed errors, never silent fallbacks.
- Every error path handled explicitly; no unhandled rejections, no TODOs, no stubs.

VERIFY (before you say done):
- Run npm run build, npm test, npm run lint. All green, zero warnings.
- Tests cover every public function, edge case, and error path.
- Report proof: the commands you ran, the test count, failures (0), and the lint result. Any failure: fix the cause, re-run the whole gate, never ship red.
```

820 characters — inside the 1–1000 gate. Fill in `[APP]`, `[FEATURES]`, and `[STACK]` for your project; everything else is ready to paste as written.

## Why this shape

- **Role first, scope second:** the agent knows who it is and what "done" means before it writes a line — one repo, one entrypoint, no follow-ups.
- **Constraints are concrete, not vibes:** the exact escape hatches are named (`any`, `as any`, `@ts-ignore`, `@ts-expect-error`, `eslint-disable`), so there is nothing to interpret.
- **Verification is a loop with proof:** build + test + lint must all be green, and the agent must show the commands, the test count, and the lint result. A failure sends it back to the cause, never to shipping red.

## Run it

```sh
python3 main.py                 # writes /output/entry.txt
python3 main.py --output out/   # or to a directory of your choice
MAKEFUN_OUTPUT_DIR=out/ python3 main.py
```

Python 3.13, standard library only, no network. Running it twice to two different directories produces byte-identical output.
