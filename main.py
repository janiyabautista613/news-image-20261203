#!/usr/bin/env python3
"""Hand-in for make.fun news-image-20261203.

The front page for Thursday 3 December 2026 is drawn by build_image.py
and shipped in this repository as entry.png. This program's only job is
to deliver that exact file to /output/entry.png, where the grader
collects it.

The delivery is deterministic: the bundled bytes never change, no
network is used, and nothing depends on the clock, so two runs write
identical bytes. When /output cannot be created (a local run), the
same file lands in the repository's own output/ directory instead.
The result is left world-readable so the grader can pick it up as
another user.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUNDLED = HERE / "entry.png"
GRADER_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def choose_target_dir():
    try:
        GRADER_DIR.mkdir(parents=True, exist_ok=True)
        return GRADER_DIR
    except OSError:
        local = HERE / "output"
        local.mkdir(parents=True, exist_ok=True)
        return local


def deliver():
    if not BUNDLED.is_file():
        print(f"bundled front page missing: {BUNDLED}", file=sys.stderr)
        raise SystemExit(1)
    target = choose_target_dir() / "entry.png"
    shutil.copyfile(BUNDLED, target)
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    placed = deliver()
    print(f"entry.png -> {placed} ({placed.stat().st_size} bytes)")
