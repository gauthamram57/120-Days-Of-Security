# Open Source Secrets — TCS HackQuest 11 (400 pts)

**Status: unresolved — the flag-bearing source repository is deleted/private
and the deployed app has no admin/flag route. A formal report and email draft
are included in this folder.**

All original challenges except this one are marked solved on the dashboard
(12 solved). A new challenge, CIPHER SPICE (300), appeared later in the contest
and was not part of the original set.

## What was recovered

- Expired Flask session cookie payload:
  `{"user_id":1,"username":"camy-anderson","role":"user"}`
- Flask `SECRET_KEY`: **`papamama`** (verified against the expired cookie)
- Old GitHub handle: **`camdy1845`** (from the `camy-anderson` profile README
  commit history)
- Intended repo: `https://github.com/camy-anderson/To-do-List` — **404**
- Deployed app: only `/` and `/static/*`; `/admin`, `/secrets`, `/dashboard`,
  `/tasks`, `/flag` and other common routes all 404
- The CSS still has the original admin/secret classes (`.secret-list`,
  `.secret-value`, `.admin-info-grid`), proving the original admin page existed
  in the source, but it is not part of the deployment.

## Files

| Path | What it is |
|---|---|
| `Open Source Secrets - Report.md` | Formal technical report for the TCS team (full chain, all attempts, blocker, request) |
| `report_email.txt` | Ready-to-send email draft to careers@tcs.com |
| `Open Source Secrets - Writeup.md` | Full OSINT chain, evidence and blocker |
| `artifacts/cookie.txt` | The expired Flask session cookie |
| `artifacts/cookie_decoded.json` | Decoded payload |
| `artifacts/secret_crack.py` | Verifies the cookie against `papamama` |
| `artifacts/routes.txt` | Route enumeration (only `/` + static exist) |
| `artifacts/index.html`, `app.js`, `style.css`, `background.jpg` | App artifacts |
| `artifacts/github_profile_history.txt` | GitHub history showing `camdy1845` + `To-do-List` |
| `artifacts/repo/` | Clone of the surviving profile repo |
| `screenshots/01-platform-challenge.png` | Platform challenge card |

## Additional evidence (fresh investigation)

- `camy-anderson/To-do-List` is 404 on the web UI, the GitHub API and `git`.
- `camdy1845` (old handle) is also 404.
- No capture exists in Wayback, Common Crawl (2024–2026), Software Heritage,
  GH Archive/ClickHouse, Docker Hub, GHCR or GitHub Pages.
- The GitHub account has no public events; the profile repo has no hidden blobs,
  wiki, projects, issues, releases or packages. All 10 forks contain only the
  unchanged README.
- `camy.anderson@atomicmail.io` is a real, active Atomic Mail account. The known
  secrets (`papamama`, `camdy1845`, `welcome123`) are not its password; it has a
  recovery email configured but the masked address is not shown. It was not
  brute-forced and no password reset was completed.

## Next step

Send `report_email.txt` to `careers@tcs.com` with the CT/DT ID and the evidence
in this folder. The challenge needs the `To-do-List` repository (or its admin
page/flag source) restored to be solvable. Do not submit a guessed flag.
