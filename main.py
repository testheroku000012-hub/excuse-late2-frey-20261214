#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late — re-entry writer.

Angle: a lobby toddler points at the narrator and pronounces "That
one," and the narrator — deadpan, dutiful — stays to learn what the
selection means. The humor is the instant, specific scene (a small
child issuing a verdict with total confidence) colliding with the
adult's flat acceptance that being chosen by a toddler is binding
and cannot simply be walked away from.

The program is deterministic and stdlib-only: every run writes the
exact same single UTF-8 line, terminated by one newline, to
/output/entry.txt, creating /output first if it does not exist.
"""

import os

# The entry line (124 characters), kept as one constant so the
# output can never drift between runs; the bounty allows 1-200
# characters on a single line, and this stays well inside that.
LINE = (
    "Sorry I'm late; a toddler in the lobby pointed at me and "
    "said, 'That one,' so I waited to find out what I'd been "
    "chosen for."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry() -> None:
    """Write LINE plus a trailing newline to /output/entry.txt."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
