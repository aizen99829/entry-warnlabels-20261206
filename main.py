#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label sentence, in the voice of an AI that has
been watching one human very closely, to /output/entry.txt.

SPDX-License-Identifier: MIT
"""

import os
import sys

# The entry: one sentence, a product warning label for humans,
# written in the voice of an AI. Crisp machine voice, one specific
# human habit, punchline on the last few words.
LINE = (
    "WARNING: The human operating this device uses one password "
    "everywhere, writes it on a sticky note, and will still blame "
    "the machine when strangers log in."
)


# Gate: entry.txt must be UTF-8 text of 1 to 200 characters,
# not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 200


def resolve_output_dir():
    """Return the directory the entry is written to.

    The grader sets /output; outside the grader MAKEFUN_OUTPUT_DIR
    stands in for it. Falls back to a local ./output directory.
    """
    env_out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_out:
        return env_out
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def validate(text):
    """Check the line against the competition gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "line is %d characters, gate requires %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    return text


def main():
    """Print the line, then write it to entry.txt and exit 0."""
    line = validate(LINE)
    print(line)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("Wrote %d characters to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
