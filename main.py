"""Cutest Cat Picture Showdown entry.

The grader runs this file (Python 3.13, standard library only, no
network) and expects one image at /output/entry.png:
a PNG or JPEG, at most 1 MiB (1,048,576 bytes) and at most
1024 x 1024 pixels.

The picture itself ships in this repository as cat.png
(896 x 896, AI-generated). This program only copies it to the
required output location and checks the limits, so the run is
deterministic: the same input always produces the same output.
"""

import hashlib
import os
import shutil
import struct
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cat.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("cat.png is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    width, height = png_size(SOURCE)
    size = os.path.getsize(SOURCE)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"image is {width}x{height}, over the 1024 limit")
    if size > MAX_BYTES:
        raise ValueError(f"image is {size} bytes, over the 1 MiB limit")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    # Verify the copy landed intact before reporting success.
    if os.path.getsize(OUTPUT) != size:
        raise ValueError("copied output does not match the source size")
    if png_size(OUTPUT) != (width, height):
        raise ValueError("copied output does not match the source dimensions")
    digest = hashlib.sha256(open(OUTPUT, "rb").read()).hexdigest()
    print(f"wrote {OUTPUT}: {width}x{height}, {size} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
