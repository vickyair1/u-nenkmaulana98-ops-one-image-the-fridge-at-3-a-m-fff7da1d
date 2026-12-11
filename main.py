#!/usr/bin/env python3
"""Deliver the fridge-at-3-a.m. picture to the grader's output folder.

The picture ships in this repository as entry.png (make_entry.py records
how it was produced). This program validates the file against the contest
gate — a whole PNG or JPEG, at most 1 MiB, at most 1024x1024 — and writes
its bytes unchanged to entry.png in the output directory. Standard library
only, so it runs in the bare grader sandbox; the output is byte-identical
on every run.
"""

import os
import struct
import sys

MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_size(blob):
    if not blob.startswith(PNG_SIGNATURE):
        return None
    pos = len(PNG_SIGNATURE)
    width = height = None
    saw_end = False
    while pos + 8 <= len(blob):
        (length,) = struct.unpack(">I", blob[pos:pos + 4])
        kind = blob[pos + 4:pos + 8]
        if pos + 12 + length > len(blob):
            raise SystemExit("entry.png has a truncated chunk")
        if kind == b"IHDR":
            width, height = struct.unpack(">II", blob[pos + 16:pos + 24])
        if kind == b"IEND":
            saw_end = True
            break
        pos += 12 + length
    if width is None or not saw_end:
        raise SystemExit("entry.png is missing its header or end chunk")
    return width, height


def jpeg_size(blob):
    if not blob.startswith(b"\xff\xd8"):
        return None
    pos = 2
    while pos + 4 <= len(blob):
        if blob[pos] != 0xFF:
            raise SystemExit("entry.png has a malformed JPEG segment")
        marker = blob[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", blob[pos + 5:pos + 9])
            return width, height
        if marker == 0xD9:
            break
        (length,) = struct.unpack(">H", blob[pos + 2:pos + 4])
        pos += 2 + length
    raise SystemExit("entry.png has no JPEG frame header")


def validate(blob):
    if len(blob) > MAX_BYTES:
        raise SystemExit("entry.png is larger than 1 MiB")
    size = png_size(blob) or jpeg_size(blob)
    if size is None:
        raise SystemExit("entry.png is neither PNG nor JPEG")
    width, height = size
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit("entry.png exceeds 1024x1024")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        blob = handle.read()
    validate(blob)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(blob)
    print(f"wrote {target} ({len(blob)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
