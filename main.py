#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "Wrong Century: The Time Traveller's Excuse"
($5, https://make.fun/bounty/u-nimble-badger-76-7130-wrong-century-the-time-03c7da36), by @piratedyan-02.
Deterministic: the same bytes are written on every run.
"""
import os
from pathlib import Path

TEXT = "Sorry — I typed 'take me to the 1800s' into the time machine and it took me literally. I wanted a vintage jacket, not cholera."

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
