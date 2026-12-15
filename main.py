"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short funny line to /output/entry.txt: the text an alarm
clock would send its owner at 5 A.M., ending with a period.
"""

import os

LINE = (
    "5:00 A.M. Congratulations, you have been selected "
    "for consciousness. No exchanges."
)


def main() -> None:
    # Gate: 1-140 characters, one line, ends with a period.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
