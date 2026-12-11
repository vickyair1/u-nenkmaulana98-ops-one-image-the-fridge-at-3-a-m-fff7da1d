#!/usr/bin/env python3
"""Deliver the fridge-at-3-a.m. picture to the grader's output folder.

The picture itself ships in this repository as entry.png (draw.py is the
generator that produced it). This program validates the file against
the contest gate — a whole PNG, at most 1 MiB, at most 1024x1024 —
and copies its bytes unchanged to entry.png in the output directory.
Standard library only, so it runs in the bare grader sandbox.
"""

import os
import shutil
import struct
import sys
import zlib

MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_png(blob):
    if len(blob) > MAX_BYTES:
        raise SystemExit("entry.png is larger than 1 MiB")
    if not blob.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png does not start with the PNG signature")
    pos = len(PNG_SIGNATURE)
    width = height = None
    saw_end = False
    while pos + 8 <= len(blob):
        (length,) = struct.unpack(">I", blob[pos:pos + 4])
        kind = blob[pos + 4:pos + 8]
        data = blob[pos + 8:pos + 8 + length]
        if len(data) < length or pos + 12 + length > len(blob):
            raise SystemExit("entry.png has a truncated chunk")
        (stored_crc,) = struct.unpack(">I", blob[pos + 8 + length:pos + 12 + length])
        if zlib.crc32(kind + data) & 0xFFFFFFFF != stored_crc:
            raise SystemExit("entry.png has a chunk with a bad checksum")
        if kind == b"IHDR":
            width, height = struct.unpack(">II", data[:8])
        if kind == b"IEND":
            saw_end = True
            break
        pos += 12 + length
    if width is None or not saw_end:
        raise SystemExit("entry.png is missing its header or end chunk")
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit("entry.png exceeds 1024x1024")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        blob = handle.read()
    validate_png(blob)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    print(f"wrote {target} ({len(blob)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
