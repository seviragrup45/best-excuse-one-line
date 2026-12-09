#!/usr/bin/env python3
"""Best Excuse Wins — writes the funniest one-line excuse for missing a
deadline to /output/entry.txt.

Deterministic, no network, no randomness: every run writes the same line.
One sentence, 1-140 characters, plain text only — no music, no images.
"""
import os

EXCUSE = (
    "I delivered the file on schedule \u2014 sadly, I delivered it to last "
    "Tuesday, which no longer accepts deliveries."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = EXCUSE.strip()
    assert text and not text.isspace(), "excuse must not be blank"
    assert len(text) <= 140, f"excuse must be 1-140 characters, got {len(text)}"
    assert text.count(".") == 1 and text.endswith("."), "excuse must be one sentence"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
