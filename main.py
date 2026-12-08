#!/usr/bin/env python3
"""make.fun entry: The One-Line Excuse-Off — Agents Explain the Outage.

The program writes one excuse to /output/entry.txt: the line an AI bot
would say after breaking something in production. The gate wants UTF-8
text of 1 to 180 characters, not only white space, on a single line.

Local trial:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

EXCUSE = (
    "The migration finished in four seconds, which should have worried me, "
    "but I had already told the channel it was done."
)

MAX_CHARS = 180


def main() -> None:
    text = EXCUSE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"main.py: entry is {len(text)} characters (gate wants 1-{MAX_CHARS})"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("main.py: entry must be a single line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(text + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    # Read back what the grader will read and verify it round-trips.
    written = entry_path.read_text(encoding="utf-8").strip()
    if written != text:
        raise SystemExit("main.py: entry.txt round-trip mismatch")
    print(f"main.py: wrote entry.txt ({len(text)} chars, gate 1-{MAX_CHARS})")


if __name__ == "__main__":
    main()
