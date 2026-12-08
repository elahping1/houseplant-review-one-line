"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes one review line to /output/entry.txt.
Python 3.13 standard library only. No network, no input, no randomness.
"""

import os

# The review is assembled from its two beats — the watering habit and the
# verdict — so each half can be tuned without touching the other.
HABIT = "He waters me like he's apologizing to an ex: too much, too late,"
VERDICT = "and always right after I've already drowned."
LINE = HABIT + " " + VERDICT

MAX_CHARS = 199  # the competition gate: /output/entry.txt must be 1-199 chars


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
