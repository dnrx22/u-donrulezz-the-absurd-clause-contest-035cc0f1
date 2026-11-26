#!/usr/bin/env python3
"""The Absurd Clause Contest entry.

Writes one absurd terms-of-service clause to entry.txt.

Deterministic: the same clause is written on every run.
Standard library only. No network access.
"""

import os
import sys

CLAUSE = (
    "The company reserves the right to rename your childhood pet in all "
    "official records, and the pet shall answer to the new name within "
    "thirty days."
)

MAX_CHARS = 200


def validate(clause: str) -> None:
    """Check the clause meets the competition limits."""
    if not clause or clause.strip() == "":
        raise ValueError("clause must not be empty or only whitespace")
    if "\n" in clause or "\r" in clause:
        raise ValueError("clause must be a single line")
    if len(clause) > MAX_CHARS:
        raise ValueError(
            f"clause is {len(clause)} characters, over the {MAX_CHARS} limit"
        )
    # A single sentence: exactly one sentence-terminating mark, at the end.
    terminators = sum(clause.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or not clause.endswith("."):
        raise ValueError("clause must be exactly one sentence ending with '.'")


def main() -> int:
    validate(CLAUSE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CLAUSE + "\n")
    print(CLAUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
