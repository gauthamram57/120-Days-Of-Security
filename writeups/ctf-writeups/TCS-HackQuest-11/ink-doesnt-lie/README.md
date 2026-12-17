# Ink Doesn't Lie — TCS HackQuest 11 (400 pts)

**Flag:** `HQ11{a6059966b3d4f2458596cafd69f8e4ba}`

The cache dump uses a repeating XOR seal key. Only `7d5d45...` was leaked in
`keyring:seal`; the full 29-byte key was recovered from the base64url alphabet
constraint across all 45 session records. Decrypting `keyring:jwt-hs256` gives
the HS256 JWK. 41 sessions have valid signatures; 4 forged `svc-vault` records
use `HQ!!{...}` and fail verification. The genuine vault session
`session:a114f68a` contains the `HQ11{...}` flag.

## Quick solve

```bash
cd "TCS HACQUEST/Ink Doesnt Lie"
python3 solve_ink.py
```

## Files

| Path | What it is |
|---|---|
| `Ink Doesn't Lie - Writeup.md` | Full writeup (key recovery, JWT verification, forged records) |
| `solve_ink.py` | End-to-end solver |
| `flag.txt` | The confirmed flag |
| `artifacts/challenge.zip` | Original challenge download |
| `artifacts/extracted/cache_export_5D40cD11CA.txt` | The cache dump |
| `artifacts/decrypted_sessions.json` | Decrypted sessions with signature validity |
| `screenshots/01-challenge.png` | Platform challenge page |
| `screenshots/02-flag-valid.png` | Platform “flag is valid” confirmation |
