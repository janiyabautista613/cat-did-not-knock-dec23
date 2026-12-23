# SPDX-License-Identifier: MIT
"""The Cat Clearly Did Not Knock Over That Mug.

Writes one square 1024x1024 picture to the make.fun output directory:
an orange tabby sitting bolt upright with huge innocent eyes, paws neatly
together, beside a freshly toppled teal mug. Glossy coffee spills toward
the viewer, a trail of wet paw prints leads from the mug straight to the
cat, and one front paw is faintly coffee-stained -- the evidence is damning,
the denial is total.

The picture ships in this repository as assets/entry.jpg (a whole JPEG,
which the gate accepts alongside PNG). This program validates it with the
standard library only -- JPEG markers and the 1 MiB cap -- then writes it
byte-for-byte to entry.png in $MAKEFUN_OUTPUT_DIR (or /output), so every
run produces exactly the same judged frame.
"""

import os
import sys

MAX_BYTES = 1_048_576  # gate: at most 1 MiB
EXPECTED_SIZE = (1024, 1024)  # gate: exactly 1024 by 1024


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Read width/height from a JPEG's start-of-frame segment."""
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        raise ValueError("asset is not a JPEG (missing SOI marker)")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("asset is not a whole JPEG (missing EOI marker)")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            raise ValueError(f"corrupt JPEG segment at byte {i}")
        # Skip 0xFF fill bytes that may pad a marker.
        j = i + 1
        while j < len(data) and data[j] == 0xFF:
            j += 1
        marker = data[j]
        length = int.from_bytes(data[j + 1 : j + 3], "big")
        # SOF0/SOF1/SOF2 carry precision(1) + height(2) + width(2).
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(data[j + 4 : j + 6], "big")
            width = int.from_bytes(data[j + 6 : j + 8], "big")
            return width, height
        i = j + 1 + length
    raise ValueError("no start-of-frame segment found in JPEG")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    asset = os.path.join(here, "assets", "entry.jpg")
    with open(asset, "rb") as fh:
        data = fh.read()

    if len(data) > MAX_BYTES:
        raise ValueError(f"entry is {len(data)} bytes, over the 1 MiB gate")
    size = jpeg_dimensions(data)
    if size != EXPECTED_SIZE:
        raise ValueError(f"entry is {size[0]}x{size[1]}, gate wants 1024x1024")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    # Write via a temp file in the same directory, then rename, so a
    # reader never sees a half-written entry.
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "wb") as fh:
        fh.write(data)
    os.replace(tmp_path, out_path)
    print(f"wrote {out_path} ({len(data)} bytes, {size[0]}x{size[1]} JPEG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
