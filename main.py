#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes the entry sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, no dependencies.
"""

import os

SENTENCE = "Somewhere, a dog you smiled at still thinks you're best friends, and honestly, I think you should let it."

def check_sentence(text):
    """Check the entry is one sentence of 1-280 characters before writing."""
    assert 1 <= len(text) <= 280, f"sentence must be 1-280 characters, got {len(text)}"
    assert text.strip() == text, "sentence must not have leading or trailing whitespace"
    assert text.endswith("."), "sentence must end with a period"
    assert text.count(".") == 1, "sentence must contain exactly one period"
    assert "!" not in text and "?" not in text, "sentence must be a single sentence"
    assert "http" not in text, "sentence must not contain a link"

def main():
    check_sentence(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == SENTENCE, "written file does not match the sentence"

if __name__ == "__main__":
    main()
