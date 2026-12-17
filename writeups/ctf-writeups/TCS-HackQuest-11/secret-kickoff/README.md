# Secret Kickoff — TCS HackQuest 11 (100 pts)

**Flag:** `HQ11{d0f5293a0fef174d0aedc4bf65c72643}`

The mbox artifact contains a sequence of decimals. Each value is a multiple of
1/26; multiplying by 26 and mapping 1..26 to A..Z (after undoing the one-letter
shift) gives the location **BRIGHT GREY ALPINE GORGE**. Submitting the location
unlocks a short-lived flag; the accepted value above was submitted to the
platform immediately.

## Quick solve

```bash
cd "TCS HACQUEST/Secret Kickoff"
python3 solve_kickoff.py
# recovered location: BRIGHTGREYALPINEGORGE
```

## Files

| Path | What it is |
|---|---|
| `Secret Kickoff - Writeup.md` | Full writeup (cipher, location, flag rotation) |
| `solve_kickoff.py` | Decodes the mbox fractions to the location |
| `flag.txt` | The accepted flag |
| `artifacts/secret-kickoff.mbox` | The downloaded mailbox artifact |
| `artifacts/home.html` | Challenge page with the download/submit forms |
| `artifacts/submit_response.txt`, `artifacts/after_submit.html` | Submission evidence |
| `screenshots/01-challenge.png` | Challenge page |
| `screenshots/02-correct-answer.png` | App correct-answer / flag card |
| `screenshots/03-platform-valid.png` | HackQuest “flag is valid” confirmation |
