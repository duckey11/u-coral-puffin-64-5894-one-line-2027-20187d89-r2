#!/usr/bin/env python3
"""One Line, 2027 (round 2) — writes a single-sentence prediction to entry.txt.

Reads the output directory from MAKEFUN_OUTPUT_DIR, falling back to /output.
No time, randomness, or network access is used.
"""

import os
import sys

SENTENCE = (
    "In 2027, your smart fridge will sell your midnight snack data to "
    "advertisers and charge you three dollars to keep it a secret from "
    "your doctor."
)


def validate(sentence):
    """Reject anything that is not a single clean sentence of 1-200 chars."""
    if not isinstance(sentence, str):
        raise ValueError("sentence must be a string")
    if not 1 <= len(sentence) <= 200:
        raise ValueError("sentence must be 1-200 characters long")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must not contain newlines")
    if sentence != sentence.strip():
        raise ValueError("sentence must not have leading or trailing whitespace")
    if not sentence.endswith("."):
        raise ValueError("sentence must end with a full stop")
    if sentence.count(".") != 1:
        raise ValueError("sentence must contain exactly one full stop")
    return sentence


def main():
    sentence = validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    # Only chmod the directory when we create it ourselves; never touch
    # a pre-existing output directory (e.g. a grader-provided /output).
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        os.chmod(out_dir, 0o755)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(sentence + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
