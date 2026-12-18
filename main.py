#!/usr/bin/env python3
"""Write the one-line entry for the midnight fridge bounty.

The joke avoids the stock fridge moves (the sad light, the snack
raid, the diet vow). Instead the leftovers are treated like a
committee that was supposed to transform itself into dinner.
"""

import os
from pathlib import Path

LINE = (
    "Every midnight I open the fridge hoping the ingredients have "
    "held a meeting and come back as a finished meal, and every "
    "night the meeting has been adjourned."
)


# Construction note: "adjourned" is the punchline word, so it sits
# last; the setup stays in the present tense to feel like tonight.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
