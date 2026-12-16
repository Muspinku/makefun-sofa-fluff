#!/usr/bin/env python3
"""Sofa Fluff Denial: writes the entry picture to /output/entry.png.

The picture shows a golden retriever sitting proudly amid exploded sofa
cushion fluff, torn cushion skin worn as a hat, fluff on its nose, one paw
raised as if swearing innocence, innocent side-eye, destroyed sofa behind.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    limit = 1024 * 1024
    if size > limit:
        print(f"entry.png is {size} bytes, over the {limit}-byte gate", file=sys.stderr)
        return 1
    print(f"wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
