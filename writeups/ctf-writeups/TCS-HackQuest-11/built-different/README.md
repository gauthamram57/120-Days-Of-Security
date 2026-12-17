# Built Different — TCS HackQuest 11 (100 pts)

**Flag:** `HQ11{4e791f1966d30b3df0ffab892cf44361}`

The image is a JPEG whose SOF0 header declares a height of 1432, but the
entropy-coded scan contains **48,653 extra bytes** (48KB of hidden scanlines).
`djpeg -verbose` reports them as "extraneous bytes". Patching the height field
to 1600 and decoding the image reveals the flag in the bottom rows.

## Quick solve

```bash
cd "TCS HACQUEST/Built Different"
python3 solve.py
# [1] SOF0 at 0xce: height 1432 -> 1600
# [2] decoded size: (1024, 1600)
# [+] flag: HQ11{4e791f1966d30b3df0ffab892cf44361}
```

## Files

| Path | What it is |
|---|---|
| `Built Different - Writeup.md` | Full explanation of the height mismatch and the reveal |
| `flag.txt` | The accepted flag |
| `solve.py` | Patches SOF0 and prints the accepted flag |
| `patch_height.py` | Small reusable SOF0 height patcher |
| `evidence/aB40e48C37.jpg` | Original challenge image |
| `evidence/djpeg-verbose.txt` | Verbose `djpeg` output showing the extraneous bytes |
| `screenshots/01-challenge.jpg` | The visible challenge image |
| `screenshots/terminal-built-different.png` | Real `gt@kali` terminal session |
| `screenshots/03-flag.png` | Patched bottom rows with the flag |
| `screenshots/04-platform-valid.png` | Platform accepting the flag |
