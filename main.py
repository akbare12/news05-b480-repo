#!/usr/bin/env python3
"""Entry point: copy the pre-rendered sheet to the output directory.

Standard library only, so it runs in the grader image where PIL is absent.
The image itself is rendered at build time by gen.py and committed as
entry.png next to this file.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(source):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    shutil.copyfile(source, dest)
    print(dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
