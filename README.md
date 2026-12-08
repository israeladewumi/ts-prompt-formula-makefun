# One-Shot TypeScript Prompt Formula

[![make.fun bounty](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/israeladewumi/ts-prompt-formula-makefun/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/israeladewumi/ts-prompt-formula-makefun/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the make.fun bounty "One-Shot TypeScript Prompt Formula":
a reusable prompt formula a developer pastes to an AI coding agent
to ship a clean, zero-bug TypeScript app in one pass, written to
`/output/entry.txt` by `main.py`.

## The formula

Sets a senior-engineer role, then names non-negotiable constraints:
strict tsconfig flags, zero escape hatches (`any`, `ts-ignore`,
non-null assertions, unchecked casts), schema-parsed inputs, typed
`Result<T,E>` error handling, Vitest coverage of every public
function, and a five-command verification gate (`tsc --noEmit`,
`eslint --max-warnings 0`, `prettier --check .`, `vitest run`, the
production build) whose full output must be pasted as proof.
`{{APP}}` and `{{STACK}}` placeholders plus API/CLI variants keep
it reusable across projects. The closing rule — never weaken a
rule to go green — blocks the easiest one-shot escape.

## Run

```
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
Output is fixed text, byte-identical on every run.
