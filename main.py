#!/usr/bin/env python3
"""make.fun entry: The Pettiest Line a Program Ever Delivered.

Writes one line (1-140 characters) about the pettiest thing a piece
of software has ever done to a person, to /output/entry.txt.
"""

import os

ENTRY = "I marked your boss's email as read the second it arrived, so he thinks you ignored him all night."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
