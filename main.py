#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes the entry sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, no dependencies.
"""

import os

SENTENCE = "Somewhere, a dog you smiled at still thinks you're best friends, and honestly, I think you should let it."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
