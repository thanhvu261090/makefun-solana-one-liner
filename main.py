"""One-line pitch for Solana, written for make.fun's
"The Solana One-Liner Open" bounty.

Writes a single line of copy to MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only — the grader installs nothing.
"""

import os

ENTRY = (
    "Solana settles your payment before the barista finishes your coffee "
    "- thousands of transactions a second, for less than a cent."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
