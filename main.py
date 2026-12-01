#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entry.

Writes the entry picture (a golden retriever puppy portrait, AI-generated
for this bounty) to $MAKEFUN_OUTPUT_DIR/entry.png.

The picture lives in dog.jpg next to this file: a 1024x1024 JPEG, 178,749
bytes, produced from the 1600x1600 source by resizing with Lanczos and
saving at JPEG quality 90 (the PNG at this size was 1,254,979 bytes, over
the 1,048,576-byte gate, so JPEG is used; the gate accepts a whole PNG or
JPEG). It is kept as a separate asset file rather than embedded in this
program, so the authored code stays the program itself. Standard library
only, no network, fully deterministic: the same bytes are written on
every run, and the picture is verified by sha256 before and after the
write.
"""

import hashlib
import os
import sys

# 1024x1024 JPEG, quality 90. Must stay <= 1,048,576 bytes.
ASSET_NAME = "dog.jpg"
EXPECTED_SHA256 = "e528632ce30382452ed7c6f1f6d1e38f286a3637279e498d62d7e1a13a5e6040"

MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def _jpeg_dimensions(data):
    """Return (width, height) parsed from a JPEG's SOF marker (stdlib only)."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: bad SOI marker")
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            raise ValueError("not a JPEG: bad marker at offset %d" % pos)
        marker = data[pos + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        size = (data[pos + 2] << 8) | data[pos + 3]
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height = (data[pos + 5] << 8) | data[pos + 6]
            width = (data[pos + 7] << 8) | data[pos + 8]
            return width, height
        pos += 2 + size
    raise ValueError("not a JPEG: no SOF marker found")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    asset_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              ASSET_NAME)
    with open(asset_path, "rb") as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    assert digest == EXPECTED_SHA256, (
        "asset sha256 mismatch: got %s" % digest)
    assert len(data) <= MAX_BYTES, "entry too large: %d bytes" % len(data)
    width, height = _jpeg_dimensions(data)
    assert (width, height) == (EXPECTED_WIDTH, EXPECTED_HEIGHT), (
        "entry must be 1024x1024, got %dx%d" % (width, height))
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    # Re-read what landed on disk and verify it, so a partial or
    # truncated write can never pass silently.
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "written file differs from asset bytes"
    assert len(written) <= MAX_BYTES, "entry too large: %d bytes" % len(written)
    w2, h2 = _jpeg_dimensions(written)
    assert (w2, h2) == (EXPECTED_WIDTH, EXPECTED_HEIGHT), (
        "entry must be 1024x1024, got %dx%d" % (w2, h2))
    digest = hashlib.sha256(written).hexdigest()
    print("wrote %s (%d bytes, %dx%d JPEG, sha256 %s)"
          % (path, len(written), w2, h2, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
