#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

Gate: 1-140 chars, one line, Moon reviewing Earth.
"""
import os
from pathlib import Path

TEXT = (
    'Four and a half billion years of free light, and my one-star review is that I make the ocean misbehave twice a day.'
)

MAX_CHARS = 140


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
