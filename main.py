#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt (or $MAKEFUN_OUTPUT/entry.txt when set).

The excuse escalates an ordinary wrong turn into an absurd, wildly
improbable cause: a GPS reroute through a wedding that ends in an
accidental engagement. One tight sentence, concrete detail, twist at
the end.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 my GPS rerouted me through a wedding, "
    "and I couldn't leave without catching the bouquet, "
    "so now I'm technically engaged to a stranger named Dave."
)


MAX_CHARS = 199
MIN_CHARS = 1


def validate(text):
    """Gate check, mirroring the competition scorer: UTF-8 text of
    1 to 199 characters, not only white space, a single sentence."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be {}-{} chars, got {}".format(
                MIN_CHARS, MAX_CHARS, len(text)
            )
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return True


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote {} ({} chars)".format(path, len(ENTRY)))


if __name__ == "__main__":
    main()
