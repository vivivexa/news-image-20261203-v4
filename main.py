#!/usr/bin/env python3
"""Entry program for the make.fun bounty news-image-20261203 (v4).

The entry image is the entry.png beside this file: a visual-first front
page summing up Thursday 3 December 2026 — thirteen drawn scenes, a
numbers band, a pin map and eighteen sourced briefs. This program checks
the PNG against the gate's limits (whole file, at most 1 MiB, at most
1024x1024) and copies it byte-for-byte to /output/entry.png (or to
$MAKEFUN_OUTPUT_DIR/entry.png outside the grader's container).
Standard library only; no network; deterministic.
"""

import os
import struct
import sys
import zlib
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_facts(data: bytes) -> tuple[int, int]:
    """Return (width, height) after walking every chunk and checking CRCs."""
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        raise ValueError("entry.png does not start with the PNG signature")
    pos = 8
    width = height = None
    color_type = None
    seen_plte = False
    seen_idat = False
    seen_iend = False
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos : pos + 4])
        kind = data[pos + 4 : pos + 8]
        end = pos + 8 + length
        if end + 4 > len(data):
            raise ValueError(f"chunk {kind!r} overruns the file")
        payload = data[pos + 8 : end]
        (stored_crc,) = struct.unpack(">I", data[end : end + 4])
        if zlib.crc32(kind + payload) & 0xFFFFFFFF != stored_crc:
            raise ValueError(f"chunk {kind!r} fails its CRC check")
        if kind == b"IHDR":
            if length != 13:
                raise ValueError("IHDR chunk has the wrong length")
            width, height = struct.unpack(">II", payload[:8])
            color_type = payload[9]
            if color_type not in (0, 2, 3, 4, 6):
                raise ValueError(f"IHDR colour type {color_type} is not a PNG colour type")
        elif kind == b"PLTE":
            seen_plte = True
        elif kind == b"IDAT":
            if color_type == 3 and not seen_plte:
                raise ValueError("palette image reaches IDAT before any PLTE chunk")
            seen_idat = True
        elif kind == b"IEND":
            seen_iend = True
            pos = end + 4
            break
        pos = end + 4
    if width is None or height is None:
        raise ValueError("entry.png has no IHDR chunk")
    if not seen_idat:
        raise ValueError("entry.png has no IDAT chunk (no picture data)")
    if not seen_iend:
        raise ValueError("entry.png has no IEND chunk")
    if pos != len(data):
        raise ValueError("entry.png has trailing bytes after IEND")
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()
    problems = []
    if len(data) > MAX_BYTES:
        problems.append(f"entry.png is {len(data)} bytes (max {MAX_BYTES})")
    try:
        width, height = png_facts(data)
        if width > MAX_SIDE or height > MAX_SIDE:
            problems.append(f"entry.png is {width}x{height} pixels (max {MAX_SIDE}x{MAX_SIDE})")
        if width < 1 or height < 1:
            problems.append(f"entry.png is {width}x{height} pixels (min 1x1)")
    except ValueError as exc:
        problems.append(str(exc))
        width = height = 0
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    if problems:
        print(f"main.py: copied entry.png ({len(data)} bytes) but the gate refuses it:", file=sys.stderr)
        for problem in problems:
            print(f"  picture: {problem}", file=sys.stderr)
        return 1
    print(f"main.py: wrote {target} ({len(data)} bytes, {width}x{height} pixels)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
