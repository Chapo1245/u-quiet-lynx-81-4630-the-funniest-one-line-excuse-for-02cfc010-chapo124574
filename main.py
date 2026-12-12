"""The funniest one-line excuse for being late.

Writes exactly one line (max 120 characters) to /output/entry.txt.
The joke: a tiny, specific domestic disaster with an unrepentant
tenant — vivid, human, and impossible to confuse with a template.
"""

import os

EXCUSE = (
    "A pigeon had moved into my helmet overnight and refused "
    "to vacate, pay rent, or even look slightly sorry."
)


def main() -> None:
    assert "\n" not in EXCUSE
    assert 0 < len(EXCUSE) <= 120
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
