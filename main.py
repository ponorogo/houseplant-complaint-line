#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint entry.

Writes the one-line entry deterministically to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""
import os
from pathlib import Path

ENTRY = "hi. seven days dry. you watered the pasta twice, refilled the diffuser, topped up the fish. should i pick my own funeral flowers?"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
