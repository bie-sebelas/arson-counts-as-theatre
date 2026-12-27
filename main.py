"""Arson Counts As Theatre."""

import os
from pathlib import Path

ENTRY = (
    "Marco's 7:03 PM garlic bread arrived charcoal-black, so I "
    "gave it a 94-decibel ovation; one star, and only because "
    "arson counts as tableside theatre."
)


def main() -> None:
    # Bounty gate: UTF-8 text of 1 to 180 characters, one line.
    assert 120 <= len(ENTRY.encode("utf-8")) <= 180, len(ENTRY)
    assert "Marco" in ENTRY and "7:03 PM" in ENTRY
    assert "94-decibel" in ENTRY and "garlic bread" in ENTRY
    assert "\n" not in ENTRY, "one line only"
    # Review shape: the ruined dish first, the alarm's ovation
    # second, and the one-star arson-as-theatre verdict last.
    assert ENTRY.startswith("Marco's 7:03 PM garlic bread")
    assert ENTRY.endswith("arson counts as tableside theatre.")
    assert ENTRY.index("charcoal-black") < ENTRY.index("one star")
    assert "  " not in ENTRY and ENTRY == ENTRY.strip()
    # A review needs a star verdict, and the detector's only
    # applause is its alarm: both must stay in the line.
    assert "one star" in ENTRY and "ovation" in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
