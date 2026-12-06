#!/usr/bin/env python3
"""news-image-20261206 entrypoint — standard library only.

Reads the pre-rendered Sunday Globe page from assets/entry.png,
checks it is a whole PNG inside the limits, and copies it to the
output directory. No network, no clock, no Pillow here: two runs
write byte-identical output.
"""
import os
import struct
import sys

MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_SIDE = 1024


def load_asset():
    here = os.path.dirname(os.path.abspath(__file__))
    asset = os.path.join(here, "assets", "entry.png")
    with open(asset, "rb") as fh:
        return fh.read()


def validate(blob):
    if len(blob) > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over 1 MiB" % len(blob))
    if blob[:8] != MAGIC:
        raise ValueError("entry.png is not a PNG (bad magic bytes)")
    if len(blob) < 33 or blob[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    if blob[-8:-4] != b"IEND":
        raise ValueError("entry.png is truncated (no IEND chunk)")
    wide, tall = struct.unpack(">II", blob[16:24])
    if wide < 1 or tall < 1:
        raise ValueError("entry.png has a zero dimension")
    if wide > MAX_SIDE or tall > MAX_SIDE:
        raise ValueError("entry.png is %dx%d, over 1024x1024" % (wide, tall))
    return wide, tall


def emit_output(blob):
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(blob)
    os.chmod(dest, 0o644)
    return dest


def main():
    blob = load_asset()
    wide, tall = validate(blob)
    dest = emit_output(blob)
    sys.stdout.write("wrote %s (%dx%d, %d bytes)\n" % (dest, wide, tall, len(blob)))


if __name__ == "__main__":
    main()
