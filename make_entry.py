#!/usr/bin/env python3
"""Produce entry.png from the rendered source image.

The source render (source.webp, 1600x1600) was generated for this entry:
the milk-carton night guard and the cake slice shoving the terrified
pickle toward the giant hand reaching into the fridge at 3 a.m. —
take him, not us. This script performs the deterministic finishing step only:
downscale to the gate maximum 1024x1024 and encode as JPEG (the gate
accepts a whole PNG or JPEG at /output/entry.png), which keeps the file
small for the size tie-break without visible quality loss.

Requires Pillow. No network, no randomness: same source, same bytes.
"""

import hashlib
import sys

from PIL import Image

MAX_SIDE = 1024
JPEG_QUALITY = 85


def main():
    source = sys.argv[1] if len(sys.argv) > 1 else "source.webp"
    target = sys.argv[2] if len(sys.argv) > 2 else "entry.png"
    image = Image.open(source).convert("RGB")
    image = image.resize((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
    image.save(target, "JPEG", quality=JPEG_QUALITY, optimize=True,
               progressive=False)
    blob = open(target, "rb").read()
    print(f"{target}: {len(blob)} bytes sha256={hashlib.sha256(blob).hexdigest()}")


if __name__ == "__main__":
    main()
