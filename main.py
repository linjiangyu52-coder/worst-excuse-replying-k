"""Worst excuse for replying "k" to a three-paragraph message.

Writes a single one-line excuse to /output/entry.txt. The line is
exactly 90 characters long, inside the 1-140 character limit for a
make.fun one-line entry.

The program uses only the Python standard library, takes no input,
and always produces the same output, so the result is deterministic.
"""

import os
import sys

# The entry: one worst excuse, a single line of 90 characters.
EXCUSE = "Sorry, my brain read all three paragraphs, panicked, and outsourced the reply to my thumb."

OUTPUT_PATH = "/output/entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 140


def validate_line(line):
    """Check that the entry is a single line within the length limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, not multiple lines")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry is %d characters long, but a one-line entry must be "
            "between %d and %d characters"
            % (len(line), MIN_LENGTH, MAX_LENGTH)
        )


def main():
    """Validate the excuse and write it to the output file."""
    validate_line(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print("wrote %d characters to %s" % (len(EXCUSE), OUTPUT_PATH))


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        sys.exit(1)
