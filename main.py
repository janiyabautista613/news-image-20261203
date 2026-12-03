#!/usr/bin/env python3
"""Hand-in for make.fun news-image-20261203.

build_image.py draws the front page for Thursday 3 December 2026 and
ships it in this repository as entry.png. This program only delivers
that file to the grader's output directory, /output/entry.png (or
$MAKEFUN_OUTPUT_DIR when the grader sets it).

The delivery is deterministic: the shipped bytes never change, no
network is used, and nothing depends on the clock, so two runs write
identical bytes. A local run that cannot create /output falls back to
the repository's own output/ directory. The copy is left world-readable
so the grader can collect it as another user.
"""
import os
import shutil
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent / "entry.png"
OUTDIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def place():
    if not SRC.is_file():
        print(f"bundled front page missing: {SRC}", file=sys.stderr)
        raise SystemExit(1)
    try:
        OUTDIR.mkdir(parents=True, exist_ok=True)
        dest_dir = OUTDIR
    except OSError:
        dest_dir = Path(__file__).resolve().parent / "output"
        dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(SRC, dest)
    os.chmod(dest, 0o644)
    if dest.stat().st_size != SRC.stat().st_size:
        print(f"delivered copy differs in size from {SRC}", file=sys.stderr)
        raise SystemExit(1)
    return dest


def main():
    placed = place()
    print(f"entry.png -> {placed} ({placed.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
