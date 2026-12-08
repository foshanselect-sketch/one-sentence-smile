#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes the entry sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, no dependencies.
"""

import os


def build_sentence():
    """Assemble the entry sentence from its parts."""
    opening = "Somewhere, a dog you smiled at "
    middle = "still thinks you're best friends, "
    closing = "and honestly, I think you should let it."
    return opening + middle + closing


def check_sentence(sentence):
    """Validate the sentence before writing, and verify the file after."""
    assert 1 <= len(sentence) <= 280, "sentence must be 1-280 characters"
    assert sentence == sentence.strip(), "no leading/trailing whitespace"
    assert sentence.endswith("."), "must end with a period"
    assert sentence.count(".") == 1, "must be a single sentence"
    assert "!" not in sentence and "?" not in sentence, "no ! or ?"
    assert "http" not in sentence and "://" not in sentence, "no link"


def main():
    sentence = build_sentence()
    check_sentence(sentence)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(sentence)
    with open(path, encoding="utf-8") as f:
        assert f.read() == sentence, "written file must match the sentence exactly"


if __name__ == "__main__":
    main()
