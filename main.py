"""Worst Excuse for Replying k to a Three-Paragraph Message entry.

The grader runs this file (Python 3, standard library only, no network)
and expects one short text at /output/entry.txt: UTF-8, 1 to 140
characters, not only white space. The program writes a single
one-line excuse for replying "k" to a three-paragraph message,
and nothing else.
"""

import os
import sys

LINE = "Sorry, my brain read all three paragraphs, panicked, and outsourced the reply to my thumb."
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    text = LINE.strip()
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
