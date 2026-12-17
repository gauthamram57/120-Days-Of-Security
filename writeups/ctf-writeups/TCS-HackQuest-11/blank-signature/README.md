# Blank Signature — TCS HackQuest (100 pts)

JWT `alg:none` privilege escalation on the Cyberpunk login challenge.

- **Target:** `http://challenge.tcshackquest.com:14559`
- **Category:** Web / JWT
- **Accepted flag:** `HQ11{8051e66c0f6eadba241571079e2ff21e}` (see `flag.txt`)

## Layout

| Path | What it is |
|---|---|
| `Blank Signature - Writeup.md` | Full writeup with screenshots |
| `solve.py` | Forges an `alg:none` admin token and prints the current flag |
| `flag.txt` | The exact flag that was submitted / verified |
| `flags_observed.txt` | Rotations seen while testing (flag re-mints ~every 20 s) |
| `evidence/` | Raw HTML responses + response headers |
| `screenshots/` | Login, failed login, user dashboard, admin dashboard + flag |
| `artifacts/take_shots.py` | Selenium script that captured the screenshots |
| `artifacts/auth-failed.html` | Saved failure page used for the creds screenshot |

## Quick start

```bash
cd "TCS HACQUEST/Blank Signature"
python3 solve.py
```

The server re-mints the flag roughly every 20 seconds, so run the script again
if a freshly generated value is needed at submission time.

## The bug in one line

The verifier trusts the JWT header's `alg`; a token stamped `"alg":"none"` with
an empty signature is accepted, so anyone can self-assert `role: admin`.
