"""Bitcoin Next Friday: One Number, One Reason.

Writes one line to /output/entry.txt: a single exact Bitcoin USD price
for Friday Dec 18, 2026, with the one concrete reason behind it.

Reasoning, in brief: spot Bitcoin ETFs just ended a six-week outflow
streak that drained about $7.8B, taking in $571M over the week even
after the Dec 9 Fed hike. That makes the bounce off the Dec 11 low
flow-backed rather than pure short covering, which supports a grind
toward, but not through, the $50,000 level by next Friday.
"""

from pathlib import Path

# One exact number ($49,750, just under the $50,000 level) and one
# reason (the ETF flow turn). 147 characters, inside the 160 cap.
LINE = (
    "Bitcoin $49,750 on Friday Dec 18: spot ETFs just ended a "
    "six-week, $7.8B outflow streak with $571M in, so the bid is "
    "back, not just short covering."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry line is {len(LINE)} characters")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
