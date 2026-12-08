#!/usr/bin/env python3
"""One-Line Memecoin Pitch — $NAPTIME.

Writes a single funny one-sentence pitch for an invented memecoin
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

ENTRY = "Meet $NAPTIME: the memecoin that rugged itself by falling asleep mid-launch, then pumped 400% because nobody could find the sell button either."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
