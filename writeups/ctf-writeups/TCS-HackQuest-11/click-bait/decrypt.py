#!/usr/bin/env python3
"""Decrypt the Click Bait payload.

Key construction (from Verification_Tool.ps1):
    $p7 = base64($s6f)                      -> "834f"       (shipped in the script)
    $p8 = base64(x-content-hash from CSS)   -> "e2af"       (shipped next to it)
    $k4 = $p7 + $p8
    plaintext = AES-no, XOR($encData, $k4)  -> repeating-key XOR
"""
import base64
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
ps1 = here / "extracted" / "Verification_Tool.ps1"
css = here / "extracted" / "style.css"

script = ps1.read_text()
enc_b64 = re.search(r'\$encData\s*=\s*"([^"]+)"', script).group(1)
s6f_b64 = re.search(r'\$s6f\s*=\s*"([^"]+)"', script).group(1)
hash_b64 = re.search(r'x-content-hash:\s*([A-Za-z0-9+/=]+)', css.read_text()).group(1)

part1 = base64.b64decode(s6f_b64).decode()
part2 = base64.b64decode(hash_b64).decode()
key = part1 + part2

print(f"[*] encData          : {len(base64.b64decode(enc_b64))} bytes")
print(f"[*] key fragment 1   : {part1}  (from $s6f in the PS1)")
print(f"[*] key fragment 2   : {part2}  (from the CSS x-content-hash)")
print(f"[*] key              : {key}")
print("[*] cipher           : repeating-key XOR\n")

raw = base64.b64decode(enc_b64)
plain = bytes(b ^ ord(key[i % len(key)]) for i, b in enumerate(raw))
print(plain.decode("ascii", "replace"))

m = re.search(r"HQ11\{[^}]+\}", plain.decode("ascii", "replace"))
if m:
    print(f"[+] flag: {m.group(0)}")
    sys.exit(0)
sys.exit(1)
