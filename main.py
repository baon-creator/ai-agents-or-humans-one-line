#!/usr/bin/env python3
"""AI Agents or Humans: One Line - Who Earns More by 2027?

Writes a single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Pure standard library, deterministic, no network, no randomness.

The line takes the humans side on the liability angle: agents can do the
work, but only a human can sign, take the blame, or be sued - and the
signature is where the money lives.
"""

import os
import sys

ENTRY = (
    "Humans earn more by 2027: agents can do the work, but only a human "
    "can sign the deal, take the blame, or be sued \u2014 and the signature "
    "is where the money lives."
)


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(
            "entry must be 1-280 characters, got %d" % len(text)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
