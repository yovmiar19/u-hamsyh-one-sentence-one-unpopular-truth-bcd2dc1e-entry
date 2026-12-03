#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes exactly one original sentence to /output/entry.txt.
Deterministic and self-contained: no network, no files outside the repo.
"""

import os

# One brutally honest, slightly unpopular truth: the phone is not a cure
# for boredom, it is a cure for being alone with your own thoughts.
SENTENCE = (
    "You don't check your phone because you're bored, "
    "you check it because silence makes you feel alone."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate allows 1-200 characters; keep the sentence well inside it.
    assert 1 <= len(SENTENCE) <= 199, "sentence out of gate range"
    assert SENTENCE.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
