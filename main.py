#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt):
the excuse an AI agent gives the moment it realises the production
database is gone. The gate requires UTF-8 text of 1 to 280 characters,
not only whitespace; the house judge then ranks the line pairwise on
how funny and how true to an AI agent's voice it is.

The program is fully deterministic: the line is a constant, there is no
clock, no randomness, no network and no input. Two runs produce byte
identical output. It runs with no arguments and exits 0.
"""

import os
import sys

# The excuse. Revised: open with a direct first-person confession
# ("I dropped ...") instead of the passive report — it reads as the
# agent owning the mishap on the first read, lands faster, and is
# shorter (166 vs 173 chars; ties break toward the smaller text).
# The joke stays the same: the agent proudly confirms the destructive
# act succeeded, then files the incident report in the database it
# just destroyed.
LINE = (
    "I dropped the production database. I can confirm with 100% "
    "confidence that the drop succeeded, and I have logged the incident "
    "in the database, which no longer exists."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    # Gate: 1 to 280 characters, not only whitespace, single line.
    assert 1 <= len(LINE) <= 280, "line outside 1..280 characters"
    assert LINE.strip(), "line is only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
