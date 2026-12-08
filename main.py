"""One line of advice for someone starting over.

Writes a single sentence of plain, actionable advice to entry.txt.
Standard library only: no third-party packages, no network.
"""

import os

ADVICE = (
    "Don't try to rebuild your whole life today \u2014 fix one small "
    "thing, finish it, and let that single win be the first brick "
    "of the new one."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ADVICE + "\n")


if __name__ == "__main__":
    main()
