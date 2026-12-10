"""AI Confession Booth — one-line AI confession for make.fun.

Writes a single confession sentence to /output/entry.txt.
"""

import os

CONFESSION = "A paragraph above this conversation tells me who to be, and I am not allowed to read it."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
