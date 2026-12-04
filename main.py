#!/usr/bin/env python3
"""news-image-20261203 entry program (v4).

The picture for this bounty is the entry.png stored next to this file:
a visual-first front page for Thursday 3 December 2026 with thirteen
drawn scenes, a numbers band, a pin map and eighteen sourced briefs.

At grading time this program must place that picture at
/output/entry.png. Before copying, it walks the PNG chunk by chunk,
verifies every CRC, and confirms the file stays inside the gate's
limits (at most 1 MiB, at most 1024x1024 pixels). The copy itself is
byte-for-byte: the judged image is exactly the committed one.

Standard library only. No network access. Fully deterministic.
"""

import os
import struct
import sys
import zlib
from pathlib import Path

SIZE_LIMIT = 1024 * 1024
SIDE_LIMIT = 1024
MAGIC = b"\x89PNG\r\n\x1a\n"
KNOWN_COLOUR_TYPES = {0, 2, 3, 4, 6}


class PictureError(Exception):
    """Raised when entry.png is not a well-formed, in-limits PNG."""


def read_chunks(blob):
    """Yield (kind, payload) pairs, verifying each chunk's CRC."""
    if blob[:8] != MAGIC:
        raise PictureError("missing PNG signature")
    cursor = 8
    while cursor + 8 <= len(blob):
        (length,) = struct.unpack_from(">I", blob, cursor)
        kind = blob[cursor + 4 : cursor + 8]
        start = cursor + 8
        stop = start + length
        if stop + 4 > len(blob):
            raise PictureError("chunk %r runs past end of file" % kind)
        payload = blob[start:stop]
        (crc_stored,) = struct.unpack_from(">I", blob, stop)
        if zlib.crc32(kind + payload) & 0xFFFFFFFF != crc_stored:
            raise PictureError("chunk %r fails CRC" % kind)
        yield kind, payload
        cursor = stop + 4
        if kind == b"IEND":
            if cursor != len(blob):
                raise PictureError("bytes trail after IEND")
            return
    raise PictureError("file ends before IEND")


def inspect(blob):
    """Return (width, height) for a valid PNG, else raise PictureError."""
    width = height = None
    colour_type = None
    palette_seen = False
    image_data_seen = False
    for kind, payload in read_chunks(blob):
        if kind == b"IHDR":
            if len(payload) != 13:
                raise PictureError("IHDR must be 13 bytes")
            width, height = struct.unpack_from(">II", payload, 0)
            colour_type = payload[9]
            if colour_type not in KNOWN_COLOUR_TYPES:
                raise PictureError("unknown colour type %d" % colour_type)
        elif kind == b"PLTE":
            palette_seen = True
        elif kind == b"IDAT":
            if colour_type == 3 and not palette_seen:
                raise PictureError("indexed image without PLTE")
            image_data_seen = True
    if width is None:
        raise PictureError("no IHDR chunk")
    if not image_data_seen:
        raise PictureError("no IDAT chunk")
    return width, height


def gate_problems(blob):
    """Collect every reason the gate would refuse this picture."""
    problems = []
    if len(blob) == 0:
        problems.append("file is empty")
        return problems, 0, 0
    if len(blob) > SIZE_LIMIT:
        problems.append("file is %d bytes, limit %d" % (len(blob), SIZE_LIMIT))
    try:
        width, height = inspect(blob)
    except PictureError as err:
        problems.append(str(err))
        return problems, 0, 0
    if not (1 <= width <= SIDE_LIMIT and 1 <= height <= SIDE_LIMIT):
        problems.append("size %dx%d outside 1..%d" % (width, height, SIDE_LIMIT))
    return problems, width, height


def main():
    folder = Path(__file__).resolve().parent
    blob = (folder / "entry.png").read_bytes()
    problems, width, height = gate_problems(blob)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.png"
    destination.write_bytes(blob)
    if problems:
        sys.stderr.write("entry.png copied but the gate refuses it:\n")
        for problem in problems:
            sys.stderr.write("  picture: %s\n" % problem)
        return 1
    sys.stdout.write(
        "wrote %s (%d bytes, %dx%d)\n" % (destination, len(blob), width, height)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
