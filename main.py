"""Entry for the make.fun bounty 'One-Shot TypeScript Prompt Formula'.

The program writes a reusable prompt formula to entry.txt in the
output directory: the text a developer pastes to an AI coding agent
to produce a clean, zero-bug TypeScript app in a single pass. The
text is fixed, so every run produces byte-identical output. The
formula sets the agent's role, names concrete constraints (strict
typing with no escape hatches, explicit error handling, tests, a
clean build and lint gate), defines the verification loop and the
proof required before shipping, and stays reusable through
placeholders and short variants.
"""

import os

ENTRY_PARTS = [
    "You are a senior TypeScript engineer. ",
    "Build {{APP}} with {{STACK}} in one pass.\n",
    "Non-negotiable: strict tsconfig (strict, ",
    "noUncheckedIndexedAccess, exactOptionalPropertyTypes); ",
    "zero any, ts-ignore, non-null assertions or unchecked casts; ",
    "model unknowns as discriminated unions and schema-parse ",
    "every external input. ",
    "Handle every failure with typed Result<T,E> or ",
    "domain errors: no empty catch, no silent fallback. ",
    "Small pure functions, injected dependencies, no hidden state, ",
    "no TODOs left behind.\n",
    "Tests: Vitest unit tests for every public function ",
    "(happy path, edge, failure) plus one integration test ",
    "of the main flow.\n",
    "Verify: run and paste full output of ",
    "tsc --noEmit, eslint --max-warnings 0, prettier --check ., ",
    "vitest run, and the production build. ",
    "Fix and rerun until all pass clean; ",
    "never weaken a rule to go green.\n",
    "Deliver: file tree, 5 decision bullets, ",
    "pasted proof, run steps. ",
    "Variants: swap {{STACK}}; APIs add contract tests; ",
    "CLIs add --help and exit-code tests.",
]

ENTRY = "".join(ENTRY_PARTS)

MAX_CHARACTERS = 1000

REQUIRED_FRAGMENTS = [
    "{{APP}}",
    "{{STACK}}",
    "zero any, ts-ignore",
    "typed Result<T,E>",
    "tsc --noEmit",
    "eslint --max-warnings 0",
    "vitest run",
    "never weaken a rule to go green",
]


def validate(text):
    """Check the entry against the gate before writing it out.

    The gate wants UTF-8 text of 1 to 1000 characters that is not
    only whitespace. The judge brief also wants concrete constraints,
    a verification loop with pasted proof, and reusability through
    placeholders and variants, so those fragments are checked here
    too, as are the line breaks that keep the formula paste-ready.
    """
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character cap")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count("\n") < 3:
        raise ValueError("formula must keep its line structure")
    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            raise ValueError("entry is missing: " + fragment)
    if not text.startswith("You are a senior TypeScript engineer"):
        raise ValueError("formula must open with the agent role")
    return text


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
