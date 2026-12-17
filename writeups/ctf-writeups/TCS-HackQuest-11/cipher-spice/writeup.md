# Cipher Spice — TCS HackQuest (300 pts)

> A small program guards the door, accepting only the right words. Every input is transformed and checked against a hidden value, silently rejecting anything that doesn't match. The creator is gone, but the clues remain. Uncover the hidden recipe, figure out what the program expects, and find the words that unlock the door.

**Flag:** `HQ11{7b2ad9e2d8ebb4e1d9a4cca9a786776f}`

---

## First look

The handout is a single ELF:

```
cipherspice_f6BEf690A6: ELF 64-bit LSB pie executable, x86-64, not stripped
```

Running it gives a familiar crackme prompt:

```
$ ./cipherspice_f6BEf690A6
Enter the flag: test
[-] Incorrect flag.
```

It isn't stripped, which makes this much easier. `nm` names the three important symbols:

![Symbols and the cipher disassembly](screenshots/01-disassembly.png)

```
rotate_left   0x1189
spice_cipher  0x11b9
TARGET_BYTES  0x2020
main          0x11dd
```

## The check

`main` reads characters until newline or EOF, then rejects anything that isn't exactly `0x26` = **38 bytes**. The comparison loop is:

```c
bad = 0;
for (int i = 0; i < 38; i++)
    bad |= TARGET_BYTES[i] ^ spice_cipher(input[i]);

if (bad == 0) puts("[+] Correct flag.");
```

And `spice_cipher` is only two operations:

```c
uint8_t spice_cipher(uint8_t c) {
    c ^= 0x25;
    return rotate_left(c, 1);   // 8-bit rotate left
}
```

The compiler's `rotate_left` uses 32-bit shifts without masking to a byte, but `main` only keeps the low byte of the XOR in `bad`, so the effective transform is exactly:

```
spice_cipher(c) = rol8(c ^ 0x25, 1)
```

## Inverting it

The check is byte-by-byte, so the inverse is just the reverse rotate plus the same XOR:

```
input[i] = ror8(TARGET_BYTES[i], 1) ^ 0x25
```

`TARGET_BYTES` is the 38 bytes at `.rodata` offset `0x2020`:

```
da e8 28 28 bc 24 8e 2e 88 82 38 80 2e 82 3a 80
8e 8e 22 80 28 82 38 88 22 8c 8c 88 38 88 24 3a
26 24 24 26 86 b0
```

Running `solve.py` reads those bytes out of the binary, applies the inverse, and prints the flag:

![Inverting the check](screenshots/02-solve.png)

```
$ python3 solve.py
target bytes: da e8 28 28 bc 24 8e 2e 88 82 38 80 2e 82 3a 80 ...
recovered   : HQ11{7b2ad9e2d8ebb4e1d9a4cca9a786776f}
```

Verifying against the original binary:

![The program accepts the recovered flag](screenshots/03-verified.png)

```
$ printf 'HQ11{7b2ad9e2d8ebb4e1d9a4cca9a786776f}\n' | ./cipherspice_f6BEf690A6
Enter the flag: [+] Correct flag. Submit it to the CTF platform.
```

## Why it works

There is no real key material: the program derives a fixed target from the input with a reversible one-byte transform. Since the binary is not stripped, the symbol names give away the pieces (`spice_cipher`, `TARGET_BYTES`), and the transform is its own obvious inverse. The only slightly non-obvious part is the missing byte mask in `rotate_left`; because the comparison only uses the low byte, treating it as an 8-bit rotate is correct.

## Files

- `solve.py` — reads `TARGET_BYTES` from the ELF and prints the flag
- `scratchpad.md` — analysis notes and the verified command
- `screenshots/01-disassembly.png` — symbols + cipher and compare-loop disassembly
- `screenshots/02-solve.png` — inversion output
- `screenshots/03-verified.png` — original binary accepting the flag
- `evidence/target-bytes.txt` — extracted 38-byte target
- `evidence/flag.txt` — recovered flag

**Flag:** `HQ11{7b2ad9e2d8ebb4e1d9a4cca9a786776f}`
