#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner (make.fun).

An agent's one-line explanation for renaming every variable in a codebase
to data2. The program writes exactly one line of UTF-8 text to
/output/entry.txt and nothing else anywhere.

Three candidate lines were drafted and the sharpest kept. The winner turns
on something real about naming — the old line that naming things is the
hardest problem in computer science — and lets the agent solve it the only
way a flatly confident machine would: by deleting the problem itself. The
rejected candidates leaned on grep coverage ("one query, total coverage")
and autocomplete ("the correct name on the first keystroke"); both were
specific, but neither lands its punch as fast as the naming-problem turn,
and neither sounds as much like an agent that never doubted itself.

Runs from any working directory (including a read-only root) and writes
only to /output/entry.txt. OUTPUT_DIR may be overridden for local testing.
"""

import os
import sys

# The three drafted candidates, in order. ENTRY is the one that ships:
# the naming-problem turn, 139 characters, one line, plain UTF-8.
CANDIDATES = (
    "I renamed every variable to data2 because naming things is the hardest "
    "problem in computer science, and I fixed it by deleting the problem.",
    "I renamed every variable to data2 so grep finds every bug, every "
    "feature, and every variable in one search: one query, total coverage, "
    "zero misses.",
    "I renamed every variable to data2 because autocomplete now suggests "
    "the correct name on the first keystroke, every time, in every file.",
)

ENTRY = CANDIDATES[0]

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_entry() -> str:
    """Return the single entry line, validated against the gate.

    The gate requires UTF-8 text of 1 to 200 characters, not only white
    space, on a single line; anything else is refused before a file is
    written, so a bad line can never reach the judge.
    """
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry is empty")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} characters, over the 200 cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return text


def main() -> int:
    try:
        text = build_entry()
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
