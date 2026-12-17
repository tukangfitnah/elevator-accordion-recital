#!/usr/bin/env python3
"""Write the one-line late-to-work excuse for the make.fun bounty.

The line is fixed text: a named neighbour, an exact 22 minutes trapped
in an elevator, and a consequence that outlives the lateness itself --
a Sunday recital partnership nobody auditioned for.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 stuck 22 minutes in an elevator with "
    "Mrs. Alvarez and her accordion; I'm her recital partner Sunday."
)

MIN_CHARS = 1
MAX_CHARS = 140


def output_path() -> str:
    """Return where entry.txt belongs.

    The grader reads /output/entry.txt. MAKEFUN_OUTPUT_DIR only exists
    so the same program can be exercised locally without root access
    to /output; the judged run never sets it.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def validate(line: str) -> int:
    """Refuse to ship anything outside the sealed gate; return the count.

    Intent: the punchline is the last word, "Sunday", so nothing may
    trail after it -- no second sentence, no explaining clause. The
    single-line and length checks below guard that shape as much as
    they guard the gate.
    """
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    count = len(line)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(f"entry is {count} characters, gate is 1-140")
    line.encode("utf-8")  # raises if the text cannot be UTF-8
    return count


def main() -> int:
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
