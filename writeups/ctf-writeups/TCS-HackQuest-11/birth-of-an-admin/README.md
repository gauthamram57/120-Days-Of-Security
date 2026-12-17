# Birth of an Admin — TCS HackQuest 11 (300 pts)

**Category:** Web / API (JSON-RPC, CAPTCHA, IDOR)  
**Flag (accepted):** `HQ11{843deb2ed12e9549054b95caedc9817d}`

A guest session token is enough to call two internal JSON-RPC methods:
`admin.getUserDetails` (returns the admin API key) and `debug.getSessionToken`
(turns that key into an admin session). The admin session unlocks `/secrets`.

## Quick solve

```bash
python3 solve.py
```

`solve.py` logs in as the guest in `/js/app.js`, solves the SVG arithmetic
CAPTCHA, unlocks `/_discovery`, lists the internal RPC methods, pulls the admin
API key, exchanges it for an admin session, and prints the flag from `/secrets`.

The flag is re-minted over time, so run it again if the portal asks for a fresh
value.

## Folder map

| Path | What it is |
|---|---|
| `Birth of an Admin - Writeup.md` | Full writeup with the chain and screenshots |
| `solve.py` | End-to-end exploit |
| `flag.txt` | The accepted flag |
| `flags_observed.txt` | Rotations observed, including the accepted one |
| `screenshots/` | Login, locked `/secrets`, docs, CAPTCHA, discovery/methods, admin key/session, flag |
| `artifacts/live/` | Raw JSON/HTML captured during the solve |
| `artifacts/panel_methods.html` | Evidence panel: discovery + internal methods |
| `artifacts/panel_admin.html` | Evidence panel: admin key + session token |
| `artifacts/captcha_page.html` | The SVG CAPTCHA rendered |
| `artifacts/app_js.txt` | `/js/app.js` with the guest credentials |

## The short version

1. Guest credentials are in `/js/app.js`: `ctfplayer@hq.com` / `welcome123`.
2. `/api/docs` → `/_discovery`; solve the arithmetic CAPTCHA at
   `/_discovery/captcha`, verify at `/_discovery/captcha/verify`.
3. `system.listAllMethods` exposes `admin.getUserDetails`
   (`requiresAdmin: false`).
4. `admin.getUserDetails {userId: 1}` → admin API key
   `hvn_adm_bd146ce5bce4bf529cebc886c6aaa3ef0d16ac84c653c68c`.
5. `debug.getSessionToken {apiKey: ...}` → admin session token.
6. `GET /secrets` with the admin token → flag.
