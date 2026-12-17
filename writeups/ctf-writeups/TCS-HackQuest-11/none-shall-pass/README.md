# None Shall Pass — TCS HackQuest 11 (500 pts)

**Category:** Web / JWT  
**Flag (accepted):** `HQ11{b523c5ea721e847ea4142d35df228363}`

The server signed JWTs with the RSA demo keypair from the PyJWT
documentation. The private half is printed in the docs, so a forged token with
`role=nobody` (the “TCS HackQuester” role) reveals the flag on `/dashboard`.

## Quick solve

```bash
python3 solve.py
```

`solve.py` mints a fresh `nobody` token with the published private key, calls
`/dashboard`, and prints the flag. The flag is re-minted over time; run it again
if you need a fresh value.

## Folder map

| Path | What it is |
|---|---|
| `None Shall Pass - Writeup.md` | Full writeup with the attack chain and screenshots |
| `solve.py` | Self-contained exploit (PyJWT + the docs private key) |
| `flag.txt` | The accepted flag |
| `flags_observed.txt` | Rotations observed, including the accepted one |
| `screenshots/` | Login, guest dashboard, `/key`, decoded tokens, key origin, flag |
| `artifacts/private_key.pem` | The private key published in the PyJWT docs |
| `artifacts/key_response.txt` | The server's `/key` public key |
| `artifacts/key_verification.txt` | Proof that the docs private key matches `/key` |
| `artifacts/forged_nobody.jwt` | The forged token used for the capture |
| `artifacts/dashboard_flag_final.html` | Raw dashboard HTML containing the flag |
| `artifacts/pyjwt_usage.rst.txt` | The PyJWT docs source containing the demo keypair |

## The short version

1. Login as `guest:test` → RS256 JWT cookie.
2. `GET /key` with the guest cookie → the RSA public key.
3. The public key is the exact demo key from the PyJWT RS256 usage docs, which
   includes the private key.
4. Sign `{"name":"nobody","role":"nobody",...}` with that private key.
5. Send it as the `token` cookie to `/dashboard` → flag.
