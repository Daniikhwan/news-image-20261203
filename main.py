#!/usr/bin/env python3
"""Entrypoint for the news-image-20261203 entry.

The front page is drawn by draw_news.py (Pillow, system DejaVu fonts) and
committed as entry.png. This program only copies that image to the output
directory, so both graded runs write byte-identical files.
"""
import os
import shutil
import sys

MAX_BYTES = 1048576


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    print("wrote {} ({} bytes)".format(dst, size))
    if size > MAX_BYTES:
        print("error: entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
