#!/usr/bin/env python3
"""Write the one-line joke entry to /output/entry.txt.

The entry is a single ASCII line of 95 characters (within the
competition's 1-140 limit). The program creates the output directory
if needed, writes the line as UTF-8 with no trailing newline, and
prints the character count on success.
"""

import os
from pathlib import Path

ENTRY = "My phone died at 1% just as I grabbed the charger, and I still yelled 'clear' to an empty room."


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out_path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
