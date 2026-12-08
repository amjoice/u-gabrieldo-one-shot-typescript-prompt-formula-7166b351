"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt: the text a
developer pastes to an AI coding agent to ship a clean, zero-bug
TypeScript app in a single pass. Deterministic, stdlib only, no network.
"""

import os
from pathlib import Path

FORMULA = "ONE-SHOT FORMULA — ROLE: senior staff TypeScript engineer. TASK: build [APP] on [STACK] doing [FEATURES], clean and zero-bug in a single pass. 1) TYPES: strict mode; no any, as-casts, @ts-ignore, or ! — exact types, discriminated unions, exhaustive switches, readonly where it fits; validate untrusted input at the boundary. 2) ERRORS: errors are values — every failure is a typed Result; no empty catch, no silent fallback, no unhandled promise. 3) TESTS: test first — unit + integration for happy path, edges, and every error branch before you call it done. 4) GATES (non-negotiable): tsc --noEmit, eslint --max-warnings 0, tests green, build clean. 5) VERIFY: re-read your diff, hunt type holes and missing tests, fix, re-run all gates until green; then paste a proof table: gate, command, result. Any gate red = 'not shipped'. 6) ADAPT: same formula for API (add contract tests), UI (add a11y/loading/error states), CLI (add --help, exit codes). Fill only the [brackets]; paste as-is."

OUTPUT_PATH = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(FORMULA + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
