#!/usr/bin/env python3
"""Cutest Dog Picture Showdown — entry program (stdlib only).

Copies the chosen generated image (dog.png, next to this script) to
$MAKEFUN_OUTPUT_DIR/entry.png, falling back to $OUT_DIR when
MAKEFUN_OUTPUT_DIR is not set.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "dog.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print("error: neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set",
              file=sys.stderr)
        return 1
    if not os.path.isfile(SOURCE):
        print("error: source image not found:", SOURCE, file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    src_size = os.path.getsize(SOURCE)
    dst_size = os.path.getsize(dest)
    if dst_size != src_size:
        print("error: copied size %d != source size %d" % (dst_size, src_size),
              file=sys.stderr)
        return 1
    print("wrote", dest, dst_size, "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
