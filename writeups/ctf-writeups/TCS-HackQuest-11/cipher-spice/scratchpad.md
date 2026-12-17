# Cipher Spice — scratchpad

Target: `CT20265010162_Cipher_Spice-f6BEf690A6.zip`
Artifact: `cipherspice_f6BEf690A6` (ELF 64-bit PIE, x86-64, not stripped)

## Observations

- Program prompts `Enter the flag: ` and exits 1 with `[-] Incorrect flag.`
- Symbols present: `rotate_left` (0x1189), `spice_cipher` (0x11b9), `main` (0x11dd), `TARGET_BYTES` (0x2020).
- `main` reads chars until newline/EOF; input length must be exactly `0x26` = 38 bytes.
- Compare loop (0x12f6..0x1330):
  - for i = 0..0x25 (38):
    - `c = spice_cipher(input[i])`
    - `bad |= TARGET_BYTES[i] ^ c`
  - if `bad == 0` -> `[+] Correct flag.`
- `spice_cipher(c)` disassembly:
  - `c ^= 0x25`
  - `rotate_left(c, 1)`
- `rotate_left(v, 1)` is an 8-bit left rotate. The compiler uses 32-bit shifts without masking, but `main` only ORs the low byte into `bad`, so the effective operation is `rol8(v, 1)`.

## Inversion

`t = rol8(p ^ 0x25, 1)` -> `p = ror8(t, 1) ^ 0x25`.

TARGET_BYTES (38 bytes at .rodata 0x2020):

```
da e8 28 28 bc 24 8e 2e 88 82 38 80 2e 82 3a 80
8e 8e 22 80 28 82 38 88 22 8c 8c 88 38 88 24 3a
26 24 24 26 86 b0
```

Decoded:

```
HQ11{7b2ad9e2d8ebb4e1d9a4cca9a786776f}
```

Verified:

```
$ printf 'HQ11{7b2ad9e2d8ebb4e1d9a4cca9a786776f}\n' | ./cipherspice_f6BEf690A6
Enter the flag: [+] Correct flag. Submit it to the CTF platform.
```

## Dead ends

None. The binary is not stripped, which made the symbol names (`spice_cipher`,
`TARGET_BYTES`) immediately point at the check. No need to brute force.
