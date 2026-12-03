#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — make.fun entry.

Writes one AI-generated kitten picture to <output>/entry.png.

Offline by design: the picture is shipped in this repository as
``kitten.png`` (1024x683, true PNG, 866,388 bytes) and this program
simply copies it to the output directory. No network, no model calls,
no third-party packages — only the Python standard library.

The grader runs it as ``python3 -P -s /bot/main.py`` with the repo
mounted read-only at /bot, working directory /, and the output
directory in $MAKEFUN_OUTPUT_DIR (or /output). The output file is
left world-readable (mode 0644), as the grader requires.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "kitten.png")
    if not os.path.isfile(src):
        print(f"error: asset not found: {src}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    # Write to a fresh file (never copy the read-only mode across),
    # so the result is a normal writable-then-readable file.
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        shutil.copyfileobj(fin, fout)
    os.chmod(dst, 0o644)

    size = os.path.getsize(dst)
    print(f"wrote {dst} ({size} bytes)")
    if size > 1024 * 1024:
        print("error: output exceeds 1 MiB", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
