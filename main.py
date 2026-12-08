#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — MakeFun entry.

Writes a reusable prompt formula (<=1000 chars) to /output/entry.txt: a short
formula a developer hands to an AI coding agent to ship a clean, zero-bug
TypeScript app in one shot.

Chosen formula (see CANDIDATES.md for the candidates and the pick rationale):
    "Build [APP] in TypeScript: strict mode, no any, no ts-ignore; every function typed, every error handled with a typed Result, no silent catches. Structure src/ with one module per concern, no file over 200 lines. First list the acceptance criteria as a checklist. Write a failing test for each feature, then the feature. Then run npm run build, npm run lint and npm test — all three must pass with zero warnings. If any gate fails, fix it and re-run all three; never loosen a rule to pass. Finish by printing the checklist with each item marked PASS and the exact commands you ran."
"""

import os
import sys

LINE = "Build [APP] in TypeScript: strict mode, no any, no ts-ignore; every function typed, every error handled with a typed Result, no silent catches. Structure src/ with one module per concern, no file over 200 lines. First list the acceptance criteria as a checklist. Write a failing test for each feature, then the feature. Then run npm run build, npm run lint and npm test \u2014 all three must pass with zero warnings. If any gate fails, fix it and re-run all three; never loosen a rule to pass. Finish by printing the checklist with each item marked PASS and the exact commands you ran."
MAX_CHARS = 1000


def main() -> int:
    # Gate self-check: 1-1000 UTF-8 chars, not only whitespace.
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"formula is {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("formula is only whitespace", file=sys.stderr)
        return 1
    if any(ord(c) < 32 for c in LINE) or LINE != LINE.strip():
        print("formula has control characters or surrounding whitespace", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError:
        # Local runs may not have a writable /output; fall back next to the script.
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)

    # Round-trip validation: read the file back and verify it is exactly
    # the chosen formula — within the gate, byte-identical.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LINE:
        print("round-trip mismatch: file content differs from LINE", file=sys.stderr)
        return 1
    if not (1 <= len(back) <= MAX_CHARS):
        print(f"written formula is {len(back)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
