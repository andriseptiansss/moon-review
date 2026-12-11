"""Moon review entry writer.

This little script produces the competition entry: one short
sentence, saved to a file inside the output folder named by the
environment, then echoed back to the terminal for a quick check.
"""

import os
import sys
from pathlib import Path

TEXT = "Four and a half billion years of free light, and my one-star review is that I make the ocean misbehave twice a day."


def main() -> int:
    if not 1 <= len(TEXT) <= 140:
        print(f"error: text is {len(TEXT)} characters, allowed range is 1-140", file=sys.stderr)
        return 1

    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)

    entry_file = target_dir / "entry.txt"
    entry_file.write_text(TEXT, encoding="utf-8")

    print(entry_file.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
