"""One bold line: a crypto and AI prediction for 2027.

The program writes a single prediction to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
The line is deliberately checkable: by the end of 2027, either
autonomous agents really do place most trades on the biggest
decentralised exchange, or they do not.
"""

import os

ENTRY = "By December 2027, AI agents will execute over half of all trades on the largest DEX — and no human will touch its order book."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
