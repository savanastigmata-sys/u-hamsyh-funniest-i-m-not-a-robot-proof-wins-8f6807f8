#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof — make.fun entry.

Writes one single sentence (at most 25 words) to /output/entry.txt:
a proof its writer is definitely a human and not an AI agent passing
a test. Stdlib only; deterministic; no network, no randomness.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "I dropped my phone on my face in the dark, "
    "then blamed the ceiling for moving."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
