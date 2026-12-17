# TCS HackQuest 11 — Open Source Secrets (400) — Technical Report

**Participant:** Gautham R  
**CT/DT ID:** CT20265010162  
**Challenge:** Open Source Secrets — 400 points  
**Challenge page:** https://hackquest.tcsapps.com/challenge/challenge-open-source-secrets  
**Challenge app:** http://challenge.tcshackquest.com:36417/  
**Date:** 05 December 2026  
**Status:** Unsolved — the flag-bearing admin page is not deployed and the referenced source repository is not publicly available.

---

## Executive summary

I recovered the Flask `SECRET_KEY` (`papamama`) from the expired session cookie and successfully forged an admin session, but the deployed application exposes only `/` and `/static/*`. The admin/dashboard/tasks routes that the original application's CSS clearly expects are not registered in this deployment, so the forged admin session cannot reach the flag.

The OSINT trail from the cookie is complete up to the old GitHub handle:

- `camy-anderson` GitHub profile → commit history → old handle `camdy1845` → featured repo `camy-anderson/To-do-List`.
- `https://github.com/camy-anderson/To-do-List` returns **404** from the web UI, the REST API, and `git ls-remote`.
- The old handle `https://github.com/camdy1845` also returns **404**.
- No copy of the repository exists in the Wayback Machine, Common Crawl, Software Heritage, GH Archive/ClickHouse, Docker Hub, GHCR, or GitHub Pages.
- The GitHub account has no public events, so the repository was either created privately or removed after the challenge was built.

This is consistent with the flag-bearing admin page/source being removed or made private after the challenge was deployed. In its current state the challenge cannot be completed from the provided artifacts.

**Request:** restore `camy-anderson/To-do-List` (or provide the original source/admin template), or deploy the admin route the CSS expects, or provide the flag/credit for this challenge.

---

## 1. Challenge description

> "Change is constant. But those who've known you from the beginning remember who you once were, no matter how much you've changed."
>
> An old college friend once told me that. He was the kind who kept pushing all year round, while others only showed up in October for recognition. These days, he's more interested in connecting people than creating things. Funny how times change, isn't it?

The landing page adds: **"Go on, poke around."**

The only artifact on the page is an expired Flask session cookie:

```text
eyJ1c2VyX2lkIjoxLCJ1c2VybmFtZSI6ImNhbXktYW5kZXJzb24iLCJyb2xlIjoidXNlciJ9.aSf_fg.TMLk3uq2JN4I1v2iwjZ9nOY7E4Y
```

Decoded payload:

```json
{"user_id":1,"username":"camy-anderson","role":"user"}
```

The signature timestamp is `1764228990` (2025-11-27 07:36:30 UTC).

---

## 2. Recovering the Flask secret key

The cookie is a standard Flask session cookie. Cracking its signature against `rockyou.txt` with `itsdangerous`/Flask recovers the app's `SECRET_KEY`:

```text
papamama
```

Verification performed:

1. The expired cookie verifies successfully with `papamama`.
2. A cookie signed with `papamama` and a non-dict payload (e.g. `"hello"`) causes Flask's session loader to raise a 500 (`dict('hello')`), proving the signature is valid under the app's current secret.
3. A freshly signed cookie with `{"user_id":1,"username":"camy-anderson","role":"admin"}` is accepted by the app.

**Important:** `papamama` is the Flask signing key, not the flag. The flag validator requires the format `HQ11{<32 hex characters>}`; `HQ11{papamama}` is rejected as **"Invalid Flag format."**

---

## 3. Deployed application enumeration

With a valid admin session cookie, I tested the routes the original app's CSS expects:

| Route | Result |
|---|---|
| `/` | 200 — landing page |
| `/admin` | 404 |
| `/admin/` | 404 |
| `/admin/secrets` | 404 |
| `/admin/dashboard` | 404 |
| `/admin/panel` | 404 |
| `/admin/users` | 404 |
| `/admin/tasks` | 404 |
| `/admin/info` | 404 |
| `/admin/actions` | 404 |
| `/admin/flag` | 404 |
| `/dashboard` | 404 |
| `/tasks` | 404 |
| `/task` | 404 |
| `/secrets` | 404 |
| `/secret` | 404 |
| `/flag` | 404 |
| `/flag.txt` | 404 |
| `/login` | 404 |
| `/register` | 404 |
| `/api` | 404 |
| `/api/flag` | 404 |
| `/api/secrets` | 404 |

The same results were obtained anonymously and with both `role: user` and `role: admin` cookies. The admin routes are not registered at all; they are not merely returning 403.

### Static asset enumeration

The deployment serves only:

```text
/static/css/style.css      200  14165 bytes
/static/js/app.js          200   1698 bytes
/static/img/background.jpg 200 1001701 bytes
```

A focused fuzz of common admin/source/backup/static paths found no other files. The `/static/` directory itself returns 404 (no directory listing).

### Other checks performed

- Flask debug console `/console` and `/__debugger__`: 404 (debugger disabled).
- Source map files, `.py`, `.pyc`, `config.py`, `.env`, `Dockerfile`, `requirements.txt`, templates, databases, backups: 404.
- Path traversal variants (`..`, `%2e%2e`, double encoding, backslashes, overlong UTF-8, null byte): 400/404; no source disclosure.
- Host-header variants (`localhost`, `admin.local`, `todo.local`, etc.): identical landing page.
- Nearby ports (5000, 5001, 8000, 8080, 3000, 4000, 8888, 9000, 36416–36420): closed.
- HTTPS on the challenge port: not available.
- Candidate subdomains (`todo`, `admin`, `camy`, `opensecrets`, etc. of `tcshackquest.com`): NXDOMAIN.

### CSS evidence

The deployed `style.css` still contains the original admin-page classes:

```text
.admin-header
.admin-card
.admin-info-grid
.admin-info-card
.admin-actions
.admin-badge
.secret-list
.secret-item
.secret-number
.secret-value
```

This proves the original application had an admin page that displayed numbered "secrets" with values. That page/template is **not part of the deployment**. The flag was almost certainly one of those `.secret-value` entries.

---

## 4. GitHub OSINT chain

### 4.1 The profile

The cookie username `camy-anderson` is a GitHub account:

```text
https://github.com/camy-anderson
```

The profile repository is `camy-anderson/camy-anderson` (public, 6 commits, 1 README). The commit history is the "those who've known you from the beginning remember who you once were" clue. The early commits contain:

```html
<h1 align="center">Hi 👋, I'm Camy Anderson (camdy1845)</h1>
```

and:

```text
### To-do-List
A simple task management application built as a learning project.
Repository:
https://github.com/camy-anderson/To-do-List
```

Later commits remove `(camdy1845)` from the README, but the old handle remains in the git history.

### 4.2 The old handle

`camdy1845` is presented as the old handle/identity. I tested:

- `https://github.com/camdy1845` → **404**
- `https://github.com/camdy1845/To-do-List` → **404**
- GitHub user search for `camdy1845` → no matching account
- GitHub commit search for `camdy1845` → 0 results

### 4.3 The featured repository

`https://github.com/camy-anderson/To-do-List` returns **404** from:

- the web UI,
- the REST API `/repos/camy-anderson/To-do-List`,
- `git ls-remote`.

The profile repo itself was cloned and fully inspected:

- 6 commits, 5 README blobs, 5 root trees.
- PR #1 (`camy-anderson-patch-1`) contains only README edits.
- No issues, discussions, wiki pages, projects, releases, packages, tags, or workflows.
- 10 forks exist, all created during the contest and all pointing at the same unchanged README.
- The repository is not a fork, has no hidden blobs, and `git fsck`/all objects show no deleted flag file.

### 4.4 Public archives and mirrors

| Source | Result |
|---|---|
| Wayback Machine (CDX / availability API) | Only captures of today's 404 pages; no historical capture |
| Common Crawl (2024, 2025, 2026 indexes) | No captures of `camdy1845` or `camy-anderson/To-do-List` |
| Software Heritage | Origin not found |
| GH Archive / ClickHouse `github_events` (2011–2026) | No events for `camy-anderson` or `camdy1845` |
| GitHub code search | Only the current `camy-anderson/camy-anderson` README |
| GitHub repository search | No matching To-do-List repo |
| Docker Hub | No user/image |
| GHCR (`ghcr.io/camy-anderson/...`) | No public image; anonymous pull denied |
| GitHub Pages (`camy-anderson.github.io`) | 404 |
| GitLab / Bitbucket / Codeberg / SourceHut | No matching user |

The absence of any public event or archive capture is significant: the repository was either created privately or removed before it could be crawled. It cannot be reconstructed from public sources.

---

## 5. Other non-brute-force OSINT

### 5.1 Atomic Mail

The GitHub commit email is:

```text
camy.anderson@atomicmail.io
```

Atomic Mail is a real privacy-focused encrypted email service. The address **exists** (the sign-up username check returns `409 Address already exists`), so it is an active account, not a throwaway/public inbox.

Known values do **not** work as its password:

| Value | Result |
|---|---|
| `papamama` | Incorrect password |
| `camdy1845` | Incorrect password |
| `welcome123` | Incorrect password |

The account has a recovery email configured (the "Forgot password → Recovery email" flow sends a code), but the UI does not display the masked recovery address. The other recovery method is a 12-word seed phrase, which is not present in any challenge artifact. I did **not** brute-force the password and did **not** complete a password reset; the flow was abandoned at the verification-code step.

### 5.2 Social and developer platforms

Checked without success:

- LinkedIn: `linkedin.com/in/camdy1845` does not exist; `camy-anderson` is a different real person.
- Instagram: `camdy1845` does not exist.
- Linktree: `camdy1845` does not exist; `camyanderson` is an unrelated empty profile.
- GitLab, Bitbucket, Codeberg, SourceHut: no matching user/repo.
- PyPI, npm, Docker Hub: no matching packages/images.
- HackerRank/CodeChef/Glitch: generic pages, no profile data.

### 5.3 Steganography and metadata

- `background.jpg`: AI-generated (C2PA manifest from Microsoft Designer), no steghide payload (`stegseek --seed` exhausted all seeds).
- `avatar.png`: GitHub identicon, no appended data, no LSB message.
- LSB extraction on both images: no `HQ11{`, `flag`, or `secret` strings.
- C2PA manifest: only AI-generation metadata and an authenticated Microsoft Designer ingredient URL; no flag.

---

## 6. Flag validation

- `HQ11{papamama}` → **Invalid Flag format** (the validator requires exactly 32 hex characters inside `HQ11{...}`).
- One format-valid derived candidate (MD5 of the Flask secret) was tested → **Incorrect Flag Submitted**.
- No further guesses were submitted. I did not brute-force the flag or the portal.

The true flag is a separate 32-hex value that the original admin page would display; it is not derivable from the landing page, cookie, CSS, JS, images, or public GitHub profile.

---

## 7. Conclusion

The challenge is unsolvable in its current state:

1. The deployed app contains only the landing page and static assets. The admin page that lists `.secret-value` entries is not registered.
2. The forged admin session is valid but there is no admin route to use it on.
3. The source repository that contains the admin page/template — `camy-anderson/To-do-List` — is 404 (deleted or private).
4. The old handle `camdy1845` is also 404.
5. No public archive, mirror, package registry, or search engine has a copy.
6. The Atomic Mail account is real but password/seed-protected, and it is not a public inbox.

The evidence is consistent with the flag-bearing repository/page having been removed or made private after the challenge was built. This is not a matter of a missed hint or a weak payload; the artifact that contains the flag is simply not reachable.

At the time of this report, all original challenges except Open Source Secrets are marked solved on my dashboard (12 solved). A new challenge, CIPHER SPICE (300), appeared later in the contest and is also still unsolved; it is not part of the original set.

---

## 8. Request to the TCS HackQuest team

Please review this challenge and either:

1. restore `camy-anderson/To-do-List` (or provide the original source/admin template), or
2. deploy the admin route/template that the CSS expects, or
3. provide the flag/credit for this challenge.

The evidence is preserved in this folder. I am happy to provide any additional logs or run a specific verification step if required.

---

## Appendix A — Evidence files

| File | What it is |
|---|---|
| `artifacts/cookie.txt` | The expired Flask cookie from the landing page |
| `artifacts/cookie_decoded.json` | Decoded cookie payload |
| `artifacts/secret_crack.py` | Verifies the cookie against `papamama` |
| `artifacts/routes.txt` | Route enumeration results |
| `artifacts/index.html` | Landing page source |
| `artifacts/app.js`, `artifacts/style.css` | Static assets (CSS contains the admin/secret classes) |
| `artifacts/background.jpg` | AI-generated background |
| `artifacts/avatar.png` | GitHub identicon |
| `artifacts/github_profile_history.txt` | Profile commit history showing `camdy1845` and `To-do-List` |
| `artifacts/repo/` | Clone of `camy-anderson/camy-anderson` |
| `artifacts/forge_probe.py` | Forged-cookie route probe |
| `screenshots/01-platform-challenge.png` | Platform challenge card |
| `Open Source Secrets - Writeup.md` | Full narrative writeup |

## Appendix B — Reproduction

```bash
cd "TCS HACQUEST/Open Source Secrets"

# 1. Verify the Flask secret against the expired cookie
python3 artifacts/secret_crack.py

# 2. Forge an admin cookie and probe the app
python3 artifacts/forge_probe.py

# 3. Inspect the GitHub profile history
cd artifacts/repo
git log --all --oneline --decorate
git cat-file --batch-all-objects --batch-check
```

Key values:

```text
Flask SECRET_KEY : papamama
Cookie user      : camy-anderson (user_id 1, role user)
Old handle       : camdy1845
Featured repo    : https://github.com/camy-anderson/To-do-List (404)
Profile repo     : https://github.com/camy-anderson/camy-anderson
```
