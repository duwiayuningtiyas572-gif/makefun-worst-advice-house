#!/usr/bin/env python3
"""Write one worst-advice one-liner to entry.txt."""

import os
from pathlib import Path

LINE = (
    "On my divorce lawyer's advice, I hid the $240,000 house in my "
    "brother's name; 8 months later his wife divorced him and kept "
    "it—homeless."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
