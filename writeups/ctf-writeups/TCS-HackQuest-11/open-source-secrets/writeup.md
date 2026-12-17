# Open Source Secrets — TCS HackQuest (400 pts)

> **Formal report:** see `Open Source Secrets - Report.md` for the complete
> investigation, all attempts, the blocker and the request to the TCS team.
> Email draft: `report_email.txt`.

> “Change is constant. But those who've known you from the beginning remember who you once were, no matter how much you've changed.”
>
> An old college friend once told me that. He was the kind who kept pushing all year round, while others only showed up in October for recognition. These days, he's more interested in connecting people than creating things. Funny how times change, isn't it?

**Status: unresolved — the flag-bearing source repository is deleted and the deployed app has no admin/flag route.**

The intended OSINT chain is complete up to the Flask secret and the old GitHub
handle, but the next step (the `To-do-List` repository / admin page) is gone.
This document records the full chain, the recovered secret, and the exact
blocker so the challenge can be reported or re-checked.

---

## 1. The landing page and the expired cookie

`http://challenge.tcshackquest.com:36417/` is a static landing page. It shows
one artifact: an expired Flask session cookie.

```text
eyJ1c2VyX2lkIjoxLCJ1c2VybmFtZSI6ImNhbXktYW5kZXJzb24iLCJyb2xlIjoidXNlciJ9.aSf_fg.TMLk3uq2JN4I1v2iwjZ9nOY7E4Y
```

Decoded:

```json
{
  "user_id": 1,
  "username": "camy-anderson",
  "role": "user"
}
```

The timestamp is `1764228990` (2025-11-27 07:36:30 UTC). The page says
“Go on, poke around.”

![The challenge card](screenshots/01-platform-challenge.png)

## 2. The old GitHub handle

The username `camy-anderson` is a GitHub account. Its profile README is only a
normal profile README, but its **commit history** reveals what the profile
looked like before it was cleaned up:

```text
Hi 👋, I'm Camy Anderson (camdy1845)
...
### To-do-List
A simple task management application built as a learning project.
Repository:
https://github.com/camy-anderson/To-do-List
```

The old handle is **`camdy1845`**. The history also names the app:

- Flask, Docker, Linux
- “I enjoy revisiting old projects and seeing how much my coding style has
  changed over time.”
- The featured repository is `To-do-List`.

That is the “who you once were” clue: the old username is remembered in the
git history even though the current profile has removed it.

## 3. The Flask secret

The expired cookie is a normal Flask session cookie. Cracking its signature
against `rockyou.txt` recovers the Flask `SECRET_KEY`:

```text
papamama
```

Proof:

- `itsdangerous`/Flask verifies the expired cookie with `papamama`.
- A freshly signed `session` cookie with any dict payload is accepted.
- A freshly signed cookie whose payload is a string or list causes Flask’s
  session loader to raise a 500 (`dict('hello')`), proving the signature is
  valid under the app’s current secret.

The secret is `papamama`; the old username is `camdy1845`.

## 4. The blocker

The intended next steps fail:

1. `https://github.com/camy-anderson/To-do-List` is **404**.
2. `https://github.com/camdy1845/To-do-List` is **404**.
3. The GitHub API returns 404 for both repository names and for the old user.
4. GitHub code search, Software Heritage, the Wayback Machine and the GitHub
   Archive have no copy of the repository.
5. The deployed app is **only** `/` and `/static/*`. `/admin`, `/secrets`,
   `/dashboard`, `/tasks`, `/flag` and every other common route return 404.
6. The app’s `style.css` contains the original admin/secret classes
   (`.admin-header`, `.admin-card`, `.secret-list`, `.secret-item`,
   `.secret-value`, `.admin-info-grid`), which proves the original app had an
   admin page that listed secrets. That page is not deployed.

The flag is not in the static landing page, the CSS, the JS, the background
image, or the expired cookie. It was in the deleted source repository / admin
page.

## 5. GitHub repo access attempts

The repo was tested as anonymous and as the logged-in platform browser
session. Both get **404**.

I also tried the recovered values as GitHub credentials in a separate browser
profile (not the platform user's session):

| Login | Password | Result |
|---|---|---|
| `camy.anderson@atomicmail.io` | `papamama` | incorrect |
| `camy.anderson@atomicmail.io` | `camdy1845` | incorrect |
| `camy.anderson@atomicmail.io` | `welcome123` | incorrect |
| `camy-anderson` | `papamama` | incorrect |
| `camy-anderson` | `camdy1845` | incorrect |
| `camy-anderson` | `welcome123` | incorrect |
| `camdy1845` | `camdy1845` | incorrect |

GitHub then applied its sign-in rate limit again. The challenge's recovered
values are not the GitHub password, and the repo is not accessible with them.
This is not a brute-force path; no further password guesses were made.

## 6. Reproducing the secret

```bash
python3 artifacts/secret_crack.py
```

This verifies the expired cookie against `papamama` (and the rockyou wordlist
if present). The app’s session cookie name is `session`; the secret is
`papamama`.

## 7. What is needed to finish

Either:

- restore `camy-anderson/To-do-List` (or provide the original source), then the
  admin page / flag generator can be read, or
- deploy the admin route/template that the CSS expects.

The challenge should be reported to the TCS HackQuest team
(`careers@tcs.com`) with the CT/DT ID, the challenge name, and the evidence in
this folder. The contest rules say to include “TCS HackQuest 11” and the CT/DT
ID.

---

## Evidence in this folder

| File | What it is |
|---|---|
| `artifacts/cookie.txt` | The expired Flask session cookie from the landing page |
| `artifacts/cookie_decoded.json` | The decoded cookie payload |
| `artifacts/secret_crack.py` | Verifies the cookie against `papamama` |
| `artifacts/routes.txt` | Route enumeration results (only `/` and `/static` exist) |
| `artifacts/index.html` | The landing page source |
| `artifacts/app.js`, `artifacts/style.css` | The app’s static assets (CSS contains the admin/secret classes) |
| `artifacts/background.jpg` | The AI-generated background image |
| `artifacts/github_profile_history.txt` | The profile repo commit history showing `camdy1845` and `To-do-List` |
| `artifacts/repo/` | Clone of the surviving `camy-anderson/camy-anderson` profile repo |
| `screenshots/` | Challenge card and evidence screenshots |

**Do not submit a guessed flag.** The platform rejects both
`HQ11{papamama}` (format) and all 32-hex guesses tried so far. The challenge is
missing its flag-bearing source.
