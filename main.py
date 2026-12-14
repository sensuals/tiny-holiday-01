"""Tiny Holiday Today — one invented holiday, written to /output/entry.txt."""

import os

LINE = (
    "Ice-Cube Naming Day: name one cube Gerald, drop him in your drink, "
    "and toast your shortest-lived guest before he melts away."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must fit the 140-character gate"
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE, "entry is a name plus one celebration line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
