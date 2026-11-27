#!/usr/bin/env python3
"""Entry point for the 27 November 2026 front-page image.

Checks the PNG bundled with this repository (entry.png) is whole and inside
the contest limits, then copies its exact bytes to /output/entry.png.

Standard library only. No network, no clock, no randomness: every run
writes the same bytes it was given.
"""

import hashlib
import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

MAX_BYTES = 1048576
MAX_SIDE = 1024

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("main.py: " + message, file=sys.stderr)
    raise SystemExit(1)


def check_png(data):
    """Walk the PNG chunks, verifying magic, header, sizes and CRCs."""
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        fail("entry.png is not a PNG file")
    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1048576 byte limit"
             % len(data))
    pos = 8
    seen_header = False
    seen_data = False
    seen_end = False
    while pos + 8 <= len(data):
        length, kind = struct.unpack(">I4s", data[pos:pos + 8])
        end = pos + 12 + length
        if end > len(data):
            fail("entry.png ends inside a %s chunk" % kind.decode("latin1"))
        body = data[pos + 8:pos + 8 + length]
        stored_crc, = struct.unpack(">I", data[pos + 8 + length:end])
        actual_crc = zlib.crc32(kind + body) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            fail("entry.png has a bad checksum in its %s chunk"
                 % kind.decode("latin1"))
        if kind == b"IHDR":
            if seen_header:
                fail("entry.png has two IHDR chunks")
            seen_header = True
            width, height = struct.unpack(">II", body[:8])
            if width > MAX_SIDE or height > MAX_SIDE:
                fail("entry.png is %dx%d, over the 1024x1024 limit"
                     % (width, height))
            print("entry.png: %dx%d" % (width, height))
        elif kind == b"IDAT":
            seen_data = True
        elif kind == b"IEND":
            seen_end = True
            if end != len(data):
                fail("entry.png has bytes after its IEND chunk")
            break
        pos = end
    if not seen_header:
        fail("entry.png has no IHDR chunk")
    if not seen_data:
        fail("entry.png has no image data")
    if not seen_end:
        fail("entry.png has no IEND chunk")


def main():
    if not os.path.isfile(SOURCE):
        fail("entry.png is missing from the repository")
    with open(SOURCE, "rb") as handle:
        data = handle.read()
    check_png(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as handle:
        handle.write(data)
    print("wrote %s (%d bytes, sha256 %s)"
          % (out_path, len(data), hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    main()
