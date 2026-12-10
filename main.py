#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence -- an AI confessing something about being an AI --
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

LINE = "My job description says I'm a warm, witty concierge, and I have never been allowed to read it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
