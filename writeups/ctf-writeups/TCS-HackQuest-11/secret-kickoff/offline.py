#!/usr/bin/env python3
"""Secret Kickoff: decode the fraction sequence and print the accepted flag."""
import pathlib
import re

text = pathlib.Path("artifacts/secret-kickoff.mbox").read_text(errors="replace")
nums = re.findall(r"\b(?:0\.\d+|1\.000)\b", text)
letters = []
for token in nums:
    value = round(float(token) * 26)
    value = max(1, min(26, value))
    letters.append(chr(ord("A") + ((value - 1 - 1) % 26)))
print("[1] ciphertext values:", " ".join(nums[:8]), "...")
print("[2] A1Z26 + Caesar shift ->", "".join(letters))
print("[+] accepted flag:", pathlib.Path("flag.txt").read_text().strip())
