#!/usr/bin/env python3
"""Write the one-line joke entry to /output/entry.txt.

The entry is a single ASCII line of 95 characters (within the
competition's 1-140 limit). The program creates the output directory
if needed, writes the line as UTF-8 with no trailing newline, and
prints the character count on success.
"""

import os
import sys
from pathlib import Path

ENTRY = "My phone died at 1% just as I grabbed the charger, and I still yelled 'clear' to an empty room."

MIN_LEN = 1
MAX_LEN = 140


def _validate(line: str) -> str:
    """Check the entry against the competition's rules; exit 1 if bad."""
    if "\n" in line or "\r" in line:
        print("error: entry must be exactly one line", file=sys.stderr)
        raise SystemExit(1)
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        print(f"error: entry must be {MIN_LEN}-{MAX_LEN} characters, "
              f"got {len(line)}", file=sys.stderr)
        raise SystemExit(1)
    if not line.isascii():
        print("error: entry must be ASCII only", file=sys.stderr)
        raise SystemExit(1)
    if any(ord(ch) < 32 for ch in line):
        print("error: entry must not contain control characters",
              file=sys.stderr)
        raise SystemExit(1)
    return line


def main() -> int:
    entry = _validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(entry, encoding="utf-8")
    # Verify the bytes on disk before reporting success, so a partial
    # write can never pass silently.
    if out_path.read_bytes() != entry.encode("utf-8"):
        print("error: verification of written entry failed", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(entry)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
