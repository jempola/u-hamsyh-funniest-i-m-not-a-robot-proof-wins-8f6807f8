#!/usr/bin/env python3
"""Write one sentence proving its writer is human to /output/entry.txt.

Stdlib only. The sentence is a concrete, embodied human moment: burnt
toast, an apology to the toaster, and eating it anyway.
"""

import os

SENTENCE = "I burned my toast, apologized to the toaster, and ate it anyway \u2014 that is my proof of humanity."


def main() -> None:
    # Self-check against the competition gate before writing: one sentence,
    # at most 25 words, 1-250 characters.
    words = SENTENCE.split()
    assert 1 <= len(SENTENCE) <= 250, "sentence outside 1-250 chars"
    assert len(words) <= 25, "sentence over 25 words"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
        "entry must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
