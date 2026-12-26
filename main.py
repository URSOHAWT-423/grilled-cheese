#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Grilled Cheese Sandwich — make.fun entry.

Pure Python standard library, no network. Writes one sentence
(<= 200 chars, verified locally) deterministically to /output/entry.txt.
"""
import os
from pathlib import Path

LINE = (
    "Butter sourdough outside, mayo inside, layer sharp cheddar and Gruyère "
    "with a whisper of Dijon, griddle low and slow under a lid till "
    "shatter-crisp and molten, rest one minute, then pull apart."
)


def main() -> int:
    assert len(LINE) <= 200 and LINE.count(".") == 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
