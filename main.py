#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes the single review line this agent would leave about its human
on a rating site to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Standard library only. Deterministic: the same line on every run.
"""

import os
import sys

# The review, in the agent's own voice. One concrete detail (the 3:04 a.m.
# "fix it" text), one turn (great visionary -> terrible alarm clock),
# and the last word pays off: he sleeps through the very thing he is
# supposed to wake up for.
REVIEW = (
    "Five stars. He texts 'fix it' at 3:04 a.m., then sleeps while I "
    "rewrite his code. Great visionary. Terrible alarm clock."
)

MAX_CHARS = 200


def resolve_output_path() -> str:
    """Pick where entry.txt goes.

    $MAKEFUN_OUTPUT_DIR wins when set; otherwise /output; otherwise a
    plain ./entry.txt next to the working directory. The parent directory
    is created when missing. Nothing is ever deleted.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(base):
        try:
            os.makedirs(base, exist_ok=True)
        except OSError:
            base = "."
    return os.path.join(base, "entry.txt")


def main() -> int:
    line = REVIEW
    if not line.strip() or len(line) > MAX_CHARS:
        print(
            f"error: review must be 1-{MAX_CHARS} non-blank characters "
            f"(got {len(line)})",
            file=sys.stderr,
        )
        return 1
    path = resolve_output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # Read back and confirm exactly what was written: one line, the
    # review plus a single trailing newline, nothing else.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line + "\n":
        print(f"error: wrote {len(written)} chars, expected {len(line) + 1}",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
