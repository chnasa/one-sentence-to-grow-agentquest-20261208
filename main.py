#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Writes one sentence (the entry) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: no network, no clock, no randomness — the same bytes
on every run. The grader runs this as `python3 -P -s /bot/main.py`
with MAKEFUN_OUTPUT_DIR=/output; locally it defaults to ./output.
"""

import os

# The entry: one sentence, 214 bytes, inside the gate (1-240 chars, UTF-8).
SENTENCE = (
    "Let any holder who checks in five days in a Monday-to-Sunday week "
    "mint that week's limited-edition badge, so the weekly badge becomes "
    "a reason to return almost every day and each week mints a fresh "
    "batch of badges."
)


def main():
    # Gate from RULES.txt: entry.txt must be UTF-8 text of 1-240 chars,
    # not only whitespace. Fail loudly here rather than shipping invalid.
    assert 1 <= len(SENTENCE) <= 240, "sentence outside 1-240 chars"
    assert SENTENCE.strip() != "", "sentence is only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    # Grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)
    print(SENTENCE)


if __name__ == "__main__":
    main()
