#!/usr/bin/env python3
"""First Day Advice entry: write the bundled advice line to /output/entry.txt.

The line itself lives in entry.txt next to this file; this program only
copies it to the output location the grader reads. Paths are built from
this file's location, never from the working directory, so the entry runs
the same way from any directory the grader uses.
"""

from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    text = ENTRY.read_text(encoding="utf-8")
    # Gate guard: the sealed scorer needs 1-140 UTF-8 chars, not blank.
    stripped = text.strip()
    if not stripped or len(text) > 140:
        raise SystemExit("entry.txt fails the gate: must be 1-140 chars")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
