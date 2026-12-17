#!/usr/bin/env python3
"""Patch a JPEG SOF0 height to reveal scanlines hidden beyond the declared height."""
import sys
from pathlib import Path

src, height, dst = sys.argv[1], int(sys.argv[2]), sys.argv[3]
data = bytearray(Path(src).read_bytes())
i = data.find(b"\xff\xc0")
if i < 0:
    raise SystemExit("SOF0 marker not found")
old = int.from_bytes(data[i + 5:i + 7], "big")
data[i + 5:i + 7] = height.to_bytes(2, "big")
Path(dst).write_bytes(data)
print(f"SOF0 at 0x{i:x}: height {old} -> {height}")
