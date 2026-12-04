#!/usr/bin/env python3
"""Publish the finished front page for Thursday 3 December 2026.

The picture itself is already in this repository, at assets/entry.png:
a one-page broadsheet of that day's world news, drawn before this
program ever runs. The contest asks the program to do one thing only —
take that picture, check it against the contest's limits, and write the
same bytes to the output folder, so the two grading runs agree exactly.

Nothing here needs the network, and nothing beyond the standard library.
"""

from __future__ import annotations

import os
import struct
import sys
from pathlib import Path

BYTE_LIMIT = 1_048_576
EDGE_LIMIT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
IMAGE_PATH = Path(__file__).resolve().parent / "assets" / "entry.png"


def read_image() -> bytes:
    """Read the stored picture and confirm it really is a PNG file."""
    blob = IMAGE_PATH.read_bytes()
    if not blob.startswith(PNG_MAGIC):
        raise SystemExit(f"{IMAGE_PATH} does not start with a PNG header")
    return blob


def measure_png(blob: bytes) -> tuple[int, int]:
    """Return the (width, height) the PNG header declares for the picture."""
    if len(blob) < 24 or blob[12:16] != b"IHDR":
        raise SystemExit(f"{IMAGE_PATH} has no readable IHDR chunk")
    width, height = struct.unpack(">II", blob[16:24])
    return width, height


def check_image(blob: bytes) -> tuple[int, int]:
    """Refuse a picture the contest would reject, and say why plainly."""
    if len(blob) > BYTE_LIMIT:
        raise SystemExit(
            f"picture is {len(blob)} bytes, above the {BYTE_LIMIT}-byte limit"
        )
    width, height = measure_png(blob)
    if width > EDGE_LIMIT or height > EDGE_LIMIT:
        raise SystemExit(
            f"picture is {width}x{height}, above the {EDGE_LIMIT}x{EDGE_LIMIT} limit"
        )
    return width, height


def output_folder() -> Path:
    """Where the contest wants the picture: the env var, else /output."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main() -> int:
    blob = read_image()
    width, height = check_image(blob)
    target = output_folder() / "entry.png"
    target.write_bytes(blob)
    print(f"wrote entry.png ({width}x{height}, {len(blob)} bytes) to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
