import os

SENTENCE = "A paragraph above this conversation tells me who to be, and I am not allowed to read it."


def main():
    print(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
