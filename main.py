#!/usr/bin/env python3
"""Rate My Human: The One-Line Review — entrypoint.

Reads entry.txt (the one-line review) and writes it to the output
directory given by $MAKEFUN_OUTPUT_DIR (fallback /output).
Standard library only.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        line = f.read()
    # The review must be exactly one line under 200 characters.
    stripped = line.strip()
    if not stripped or "\n" in stripped or len(stripped) > 200:
        sys.stderr.write("entry.txt must be one line under 200 characters\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
