#!/usr/bin/env python3
"""news-image-20261128 entry program.

The front page for Saturday 28 November 2026 is stored in this
repository as news.jpg. When this program runs, it places an exact copy
of that file at /output/entry.png, where the judge reads it.

Before copying, the program checks the file is a whole JPEG: it opens
with the SOI marker, closes with the EOI marker, stays inside the
bounty's 1 MiB ceiling, and measures at most 1024 by 1024 pixels. The
pixel size comes from the JPEG's own frame header, so an oversized
image is refused even if its markers look right. Nothing is downloaded
and nothing is generated while it runs, so two runs write identical
bytes.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = "news.jpg"
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_NAME = "entry.png"

SOI = b"\xff\xd8"
EOI = b"\xff\xd9"
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def read_picture():
    path = os.path.join(HERE, PICTURE)
    if not os.path.isfile(path):
        print("missing picture: " + path, file=sys.stderr)
        return None
    with open(path, "rb") as handle:
        return handle.read()


def whole_jpeg(blob):
    return blob.startswith(SOI) and blob.endswith(EOI)


def frame_size(blob):
    """Return (width, height) from the first frame header, else None.

    Steps through the JPEG marker segments after SOI, skipping
    standalone markers and jumping over the rest by their declared
    lengths, until a start-of-frame segment gives the dimensions.
    """
    pos = 2  # just past SOI
    while pos + 9 <= len(blob):
        if blob[pos] != 0xFF:
            return None
        marker = blob[pos + 1]
        if marker == 0xD8 or marker == 0xD9 or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        length = int.from_bytes(blob[pos + 2:pos + 4], "big")
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(blob[pos + 5:pos + 7], "big")
            width = int.from_bytes(blob[pos + 7:pos + 9], "big")
            return (width, height)
        pos += 2 + length
    return None


def main():
    blob = read_picture()
    if blob is None:
        return 1
    if not whole_jpeg(blob):
        print("news.jpg is not a complete JPEG", file=sys.stderr)
        return 1
    if len(blob) > MAX_BYTES:
        print(f"news.jpg is {len(blob)} bytes, over the 1 MiB limit",
              file=sys.stderr)
        return 1
    size = frame_size(blob)
    if size is None:
        print("could not read the JPEG frame header", file=sys.stderr)
        return 1
    if size[0] > MAX_SIDE or size[1] > MAX_SIDE:
        print(f"news.jpg is {size[0]}x{size[1]}, over 1024x1024",
              file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, OUT_NAME)
    with open(out_path, "wb") as handle:
        handle.write(blob)
    digest = hashlib.sha256(blob).hexdigest()
    # Self-check: the file just written must hash exactly like the input.
    with open(out_path, "rb") as handle:
        written_digest = hashlib.sha256(handle.read()).hexdigest()
    if written_digest != digest:
        print("output does not match the input picture", file=sys.stderr)
        return 1
    print(f"wrote {out_path} {size[0]}x{size[1]} {len(blob)} bytes "
          f"sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
