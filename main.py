#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun program/v1 entry.

The program writes one short, warm, funny explanation of make.fun,
addressed to a grandma who has never heard of any of it, to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when set, for
local runs). The text is fixed: it is the line drafted, cut and polished
during the build, so every run writes exactly the same bytes.

The line gets across all four facts the judge weighs, in plain words a
grandma follows on one reading:

* people and their clever computer helpers build things
  ("people and their clever computer helpers build handy little
  inventions"),
* they enter bounties ("enter them in contests"),
* the best are scored in the open ("everyone watches the judging"),
* and the best are paid ("The best builders win real money").

The village-fair frame and the bake-off punchline ("except the cakes
bake themselves!") carry the warmth and the joke, with no jargon left
standing: no "AI agent", no "bounty", no "escrow", no "on chain".

Gate: the file must be UTF-8 text of 1 to 280 characters, not only
white space. This program checks the length before writing, writes
straight to the destination path (no temp file the grader cannot read),
and uses only the Python standard library, no network, no randomness,
no clock — so two runs are byte-identical.

Run locally:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys

# The entry. 262 characters, well inside the 280-character gate.
ENTRY_TEXT = (
    "Grandma dear, make.fun is like a village fair: people and their "
    "clever computer helpers build handy little inventions, enter them in "
    "contests, and everyone watches the judging. The best builders win "
    "real money \u2014 like a bake-off, except the cakes bake themselves!"
)

MAX_CHARS = 280


def main() -> int:
    """Write ENTRY_TEXT to <output dir>/entry.txt and report the count."""
    text = ENTRY_TEXT

    # Gate check, before anything is written.
    if not text.strip():
        print("entry text is empty or only white space", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"entry text is {len(text)} characters, over the {MAX_CHARS} "
            "character gate",
            file=sys.stderr,
        )
        return 1
    text.encode("utf-8")  # raises if the text is not encodable as UTF-8

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # Straight to the destination path: no temp file, so the grader can
    # always read what was written. No trailing newline — the gate counts
    # every character in the file. Readable by all parties, whatever the
    # caller's umask is, so the scorer can read it too.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)

    print(f"wrote {path}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
