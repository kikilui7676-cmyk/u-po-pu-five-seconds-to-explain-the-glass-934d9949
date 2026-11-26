"""The cat's five-second excuse for the glass, for make.fun.

Writes the entry sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; deterministic: the same sentence every run.
"""

import os

ENTRY = "The glass and I had a deal: it stays out of my sunbeam, and it broke the deal first."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
