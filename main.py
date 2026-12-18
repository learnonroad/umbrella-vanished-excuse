"""Entry for make.fun bounty: The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Writes one funny line (at most 280 characters) in the umbrella's own voice
excusing its vanishing, to entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY_TEXT = "I did not vanish in the rain; I retired mid-storm after one gust filed a formal complaint against my spine."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
