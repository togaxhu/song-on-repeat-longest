#!/usr/bin/env python3
"""Write the song-on-repeat line to entry.txt."""

import os
from pathlib import Path

LINE = 'Bon Iver\'s "Holocene" — three winters of night buses home, rewinding just to hear "and at once I knew I was not magnificent" again.'
LIMIT = 200


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    text = LINE + "\n"
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
