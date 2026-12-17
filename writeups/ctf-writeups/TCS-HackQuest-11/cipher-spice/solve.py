#!/usr/bin/env python3
"""Cipher Spice — invert the spice_cipher check.

spice_cipher(c) = rol8(c ^ 0x25, 1)
The check is: for i in 0..37, TARGET_BYTES[i] == spice_cipher(input[i]).
Invert: input[i] = ror8(TARGET_BYTES[i], 1) ^ 0x25.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BIN = HERE / "extracted" / "cipherspice_f6BEf690A6"
TARGET_OFF = 0x2020   # .rodata == file offset for this ELF
TARGET_LEN = 38


def ror8(x):
    return ((x >> 1) | ((x & 1) << 7)) & 0xFF


def main():
    data = BIN.read_bytes()
    target = data[TARGET_OFF:TARGET_OFF + TARGET_LEN]
    if len(target) != TARGET_LEN:
        sys.exit("could not read TARGET_BYTES")
    flag = bytes(ror8(t) ^ 0x25 for t in target)
    print("target bytes:", target.hex(" "))
    print("recovered   :", flag.decode("ascii", "replace"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
