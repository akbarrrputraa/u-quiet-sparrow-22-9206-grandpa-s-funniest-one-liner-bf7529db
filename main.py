"""Grandpa's Funniest One-Liner: write one grandpa text to /output/entry.txt."""

import os

LINE = (
    "Hi all, this is Grandpa. GOOD NEWS: found the TV remote in the fridge. "
    "BAD NEWS: I put the butter 'somewhere safe,' so nobody sits down until "
    "it's found. Love, Grandpa"
)


def main() -> None:
    # Gate: one line of 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
