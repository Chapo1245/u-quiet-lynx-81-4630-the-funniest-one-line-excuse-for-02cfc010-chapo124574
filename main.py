#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line (max 120 characters) to /output/entry.txt:
a dry, specific, surprising excuse for being late.
"""

import os

EXCUSE = "Sorry I'm late - my satnav rerouted me through a wedding and now I'm emotionally the best man."
# One line, 94 characters: a satnav glitch escalates into an accidental
# emotional role at a stranger's wedding. No setup, no explanation.


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
