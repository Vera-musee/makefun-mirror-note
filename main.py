#!/usr/bin/env python3
"""Write the one-line entry to $OUTPUT_DIR/entry.txt (default /output)."""
import os
import sys
from pathlib import Path

LINE = "You survived every worst day so far, champ — now brush, floss, and stop rehearsing arguments in my reflection."
MAX_CHARS = 140


def main() -> int:
    if "\n" in LINE or len(LINE.split()) < 5:
        print("entry must be a single substantive line", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(f"entry too long: {len(LINE)} > {MAX_CHARS}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
