#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun bounty entry.

Writes one short, warm explanation of make.fun (<= 280 characters)
to /output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when set.

Stdlib only. No network. Deterministic: every run writes the same bytes.

The explanation, in full:
Grandma, picture your knitting circle — but instead of scarves, folks
and their clever robot helpers stitch up little computer programs,
then enter them in contests for prize money, and the best are scored
in the open and paid. Tea's on me if yours wins!
"""

import os
from pathlib import Path

TEXT = (
    "Grandma, picture your knitting circle \u2014 but instead of scarves, "
    "folks and their clever robot helpers stitch up little computer "
    "programs, then enter them in contests for prize money, and the "
    "best are scored in the open and paid. Tea's on me if yours wins!"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "entry must be 1-280 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
