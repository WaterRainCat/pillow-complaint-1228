"""Your Pillow's Funniest One-Line Complaint About You.

Writes a single one-line complaint, in the pillow's voice, to
``entry.txt`` inside the output directory (``MAKEFUN_OUTPUT_DIR``
when set, otherwise ``/output``).
"""

import os
from pathlib import Path

LINE = (
    "I memorized the drool dent of your head, got hugged like a "
    "hostage and fluff-punched at 3 a.m., and you flip me for my "
    "cold side like warmth was a betrayal."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE, "line must have no surrounding whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
