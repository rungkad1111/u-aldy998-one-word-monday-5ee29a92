#!/usr/bin/env python3
"""One Word Monday — entry program.

Writes the single word that sums up Monday to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The word: Backlog.

The weekend stops work; Monday is when the whole pile of it lands
back at once. Monday is not a day — it is the backlog coming back.
"""

import os
import sys

WORD = "Backlog"


def validate_word(word: str) -> None:
    """Enforce the competition gate: 1-16 characters, not only whitespace.

    Exits non-zero with a message on stderr if the word is invalid.
    """
    if not isinstance(word, str) or not (1 <= len(word) <= 16):
        print(
            f"error: entry word must be 1-16 characters, got {len(word)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if not word.strip():
        print("error: entry word must not be only whitespace", file=sys.stderr)
        sys.exit(1)


def main() -> int:
    validate_word(WORD)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
