#!/usr/bin/env python3
"""News Front Page 26 November 2026.

Writes the front-page image for 26 November 2026's world news
(entry.png, held in this repository) to /output/entry.png.

The image sums up the day in one page: Houthi missile attacks on Riyadh
and the Saudi air defences that met them, the EU split over a 45 billion
euro loan for Ukraine, Kim Jong Un's call for more tactical nuclear
weapons, new US tariffs on 14 trading partners, the AI stock sell-off,
and the Cairo tanker fire.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")
MAX_BYTES = 1_048_576


def jpeg_dimensions(path):
    """Return (width, height) of a JPEG by reading its SOF segment."""
    with open(path, "rb") as f:
        data = f.read()
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(data[i + 5:i + 7], "big")
            width = int.from_bytes(data[i + 7:i + 9], "big")
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = int.from_bytes(data[i + 2:i + 4], "big")
        i += 2 + length
    raise ValueError("no SOF segment found")


def main():
    if not os.path.exists(SOURCE):
        print(f"missing source image: {SOURCE}", file=sys.stderr)
        return 1
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    size = os.path.getsize(DEST)
    with open(DEST, "rb") as f:
        magic = f.read(2)
    if magic != b"\xff\xd8":
        print("output is not a JPEG", file=sys.stderr)
        return 1
    width, height = jpeg_dimensions(DEST)
    if width != height:
        print(f"output is not square: {width}x{height}", file=sys.stderr)
        return 1
    if size > MAX_BYTES:
        print(f"output too large: {size} bytes", file=sys.stderr)
        return 1
    print(f"wrote {DEST} ({width}x{height}, {size} bytes, valid JPEG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
