#!/usr/bin/env python3
"""
TCS HackQuest 11 - Secret Kickoff (100)

The mbox carries a fraction sequence. Each value is a multiple of 1/26,
rounded to three decimals. Multiply by 26, round, map 1..26 -> A..Z, then
shift one letter back (the custom cipher's offset):
    0.115 0.731 0.385 ... -> BRIGHTGREYALPINEGORGE
"""
import re
import sys

MBOX = "artifacts/secret-kickoff.mbox"


def main() -> int:
    text = open(MBOX, encoding="utf-8", errors="replace").read()
    # last mail contains the fraction sequence
    nums = re.findall(r"\b(?:0\.\d+|1\.000)\b", text)
    if not nums:
        print("no numbers found", file=sys.stderr)
        return 1
    letters = []
    for token in nums:
        value = round(float(token) * 26)
        value = max(1, min(26, value))
        # 1..26 -> A..Z, then undo the custom cipher's one-letter shift
        letters.append(chr(ord("A") + ((value - 1 - 1) % 26)))
    location = "".join(letters)
    print("ciphertext numbers:", " ".join(nums))
    print("recovered location:", location)
    return 0


if __name__ == "__main__":
    sys.exit(main())
