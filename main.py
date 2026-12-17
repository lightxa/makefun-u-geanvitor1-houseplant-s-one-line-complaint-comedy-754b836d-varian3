"""Houseplant complaint: one dry text after a week of neglect."""

import os
from pathlib import Path

ENTRY = (
    "You refilled the humidifier three times this week for the air, "
    "but not me once, so congrats: your fern is now a crouton with a view."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
