"""news-image-20261127: publish the 27 November 2026 world-news poster.

The poster (entry.png, stored in this repository) sums up Friday
27 November 2026: the EU summit ending deadlocked over its $1.76
trillion budget and a $49 billion Ukraine loan, Japan's $350 billion
five-year defence plan, the Mayon volcano erupting in the Philippines,
and Russia firing Zircon missiles in new overnight strikes on Kyiv
and Kharkiv. The strip carries the day's smaller stories.

This program only copies that image into the grader's output
directory, so every run writes exactly the same bytes.
"""

import hashlib
import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT_NAME = "entry.png"

MAX_BYTES = 1_048_576
WANT_WIDTH = 1024
WANT_HEIGHT = 1024


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Read width and height out of a JPEG's first SOF marker."""
    if data[:3] != b"\xff\xd8\xff":
        raise SystemExit("entry.png is not a JPEG (bad magic bytes)")
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            raise SystemExit("entry.png: broken JPEG segment")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2: height, width
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        if marker == 0xD8 or marker == 0x01 or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        size = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        pos += 2 + size
    raise SystemExit("entry.png: no SOF marker found")


def main() -> None:
    data = SOURCE.read_bytes()
    if not data:
        raise SystemExit("entry.png is empty")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    width, height = jpeg_size(data)
    if (width, height) != (WANT_WIDTH, WANT_HEIGHT):
        raise SystemExit(f"entry.png is {width}x{height}, want 1024x1024")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_NAME
    shutil.copyfile(SOURCE, target)

    # Verify the written file on its own, not by trusting the copy:
    # same bytes, same size, same dimensions as the source.
    written = target.read_bytes()
    digest = hashlib.sha256(written).hexdigest()
    if digest != hashlib.sha256(data).hexdigest():
        raise SystemExit("output bytes differ from the source image")
    if jpeg_size(written) != (WANT_WIDTH, WANT_HEIGHT):
        raise SystemExit("output image has the wrong dimensions")
    print(f"wrote {target} ({len(written)} bytes) sha256={digest}")


if __name__ == "__main__":
    main()
