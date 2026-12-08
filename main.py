"""One-Shot TypeScript Prompt Formula.

A small program that writes out a reusable prompt formula: the text a
developer pastes to an AI coding agent to ship a clean, zero-bug
TypeScript app in a single pass. Deterministic, standard library only,
no network access. The formula is emitted exactly as written to
/output/entry.txt (or $OUTPUT_PATH for a local run).
"""

import os
from pathlib import Path

FORMULA = (
    "ONE-SHOT PROMPT — paste as-is, fill only [brackets]. ROLE: senior staff "
    "TypeScript engineer. BUILD [APP] on [STACK]: [FEATURES], within "
    "[CONSTRAINTS]. CONTRACT: 1) TYPES — strict mode; no any, as, @ts-ignore, "
    "!, or unknown casts; exact types, discriminated unions, exhaustive "
    "switches; validate every untrusted input at the boundary. 2) ERRORS — "
    "every failure is a typed Result with a code and message; no empty catch, "
    "no silent fallback, no floating promise. 3) TESTS FIRST — unit + "
    "integration for happy path, edges, and each error branch. 4) GATES "
    "(non-negotiable): tsc --noEmit, eslint --max-warnings 0, tests, build: "
    "all green or it is not done. Never weaken a gate — fix the code. No "
    "TODO, placeholder, or dead code ships. 5) PROVE IT — "
    "run the app end-to-end, re-read the diff, fix, re-run every gate; then "
    "paste a proof table: gate, command, result. Red gate = NOT SHIPPED. "
    "6) ADAPT — API: +contract tests; UI: +a11y, loading/error; CLI: "
    "+--help, exit codes; library: +public API docs."
)

OUTPUT_PATH = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(FORMULA + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
