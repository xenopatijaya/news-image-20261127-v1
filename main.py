#!/usr/bin/env python3
"""Entry program for News Image 27 Nov 2026 (make.fun).

Copies the committed front-page image to the grader's output path.
No drawing, no fonts, no network: the image is built at build time
by draw.py and shipped in this repository as entry.png.
"""
import os
import shutil
import sys


def main():
    # The entry image is fixed at build time; the program only moves it
    # to wherever the grader asked for it, byte for byte.
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
