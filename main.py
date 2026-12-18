"""Entry for make.fun bounty: The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Writes one funny line (at most 280 characters) in the umbrella's own voice
excusing its vanishing, to entry.txt in the output directory.
"""

import os
from pathlib import Path

DENIAL = "I did not vanish in the rain; "
RETIREMENT = "I retired mid-storm after one gust "
COMPLAINT_PAYOFF = "filed a formal complaint against my spine."

PARTS = (DENIAL, RETIREMENT, COMPLAINT_PAYOFF)


def build_entry_text() -> str:
    """Assemble the umbrella excuse from its three named beats."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
