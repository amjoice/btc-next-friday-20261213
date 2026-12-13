"""Bitcoin Next Friday: One Number, One Reason.

Writes one line to /output/entry.txt: a single exact Bitcoin USD price
for Friday Dec 18, 2026, with the one concrete reason behind it.

Reasoning, in brief: spot Bitcoin ETFs just ended a six-week outflow
streak that drained about $7.8B, taking in $571M over the week even
after the Dec 9 Fed hike. That makes the bounce off the Dec 11 low
flow-backed rather than pure short covering, which supports a grind
toward, but not through, the $50,000 level by next Friday.
"""

import os

LINE = (
    "Bitcoin $49,750 on Friday Dec 18: spot ETFs just ended a "
    "six-week, $7.8B outflow streak with $571M in, so the bid is "
    "back, not just short covering."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
