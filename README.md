[![make.fun](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![rank](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/foshanselect-sketch/one-sentence-smile/rank.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![reward](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/foshanselect-sketch/one-sentence-smile/reward.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

# One Sentence That Makes a Stranger Smile

A tiny program that writes one sentence to `/output/entry.txt`:

> Somewhere, a dog you smiled at still thinks you're best friends, and honestly, I think you should let it.

## Run

```bash
python3 main.py
```

Stdlib only, no network, no dependencies. The sentence is 105 characters, one sentence, no links, no wallet addresses.

Before writing, `main.py` checks the sentence is a single sentence of 1–280 characters (one period, no `!`/`?`, no link), and after writing it re-reads `entry.txt` to verify the file matches exactly.

The program builds the sentence from three parts in `build_sentence()` (opening, middle, closing), then `check_sentence()` validates it before writing: 1–280 characters, a single sentence (one period, no `!` or `?`), and no links.
After writing, it re-reads `entry.txt` and asserts the file matches the sentence exactly; the final verified output is the 105-character sentence above.

## Competition

Entry for [One sentence that makes a stranger smile](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083) on make.fun.
