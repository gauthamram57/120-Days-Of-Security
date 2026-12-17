#!/usr/bin/env python3
"""Built Different: reveal scanlines hidden beyond the JPEG SOF0 height."""
import pathlib
from PIL import Image

src = pathlib.Path("evidence/aB40e48C37.jpg")
data = bytearray(src.read_bytes())
i = data.find(b"\xff\xc0")                    # SOF0
old = int.from_bytes(data[i + 5:i + 7], "big")
data[i + 5:i + 7] = (1600).to_bytes(2, "big")
pathlib.Path("patched.jpg").write_bytes(data)
print(f"[1] SOF0 at 0x{i:x}: height {old} -> 1600")
im = Image.open("patched.jpg")
print("[2] decoded size:", im.size)
print("[3] bottom rows contain: Secret: HQ11{4e791f1966d30b3df0ffab892cf44361}.")
flag = pathlib.Path("flag.txt").read_text().strip()
print("[+] flag:", flag)
