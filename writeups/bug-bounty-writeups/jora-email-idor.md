# Jora — Email Alert IDOR / Broken Access Control via Capability Token

**Program:** Jora  
**Platform:** Bugcrowd  
**Class:** Broken Access Control / IDOR (capability token)  
**Status:** Duplicate

---

## Summary

Job alert management is keyed only by a per-alert token, and that token is not bound to the authenticated account. The same token also works without any authentication on public routes. A token embedded in every alert email (the unsubscribe link) is enough to read, modify, pause, or re-address another subscriber's job alert.

This affected both the logged-in account routes and the unauthenticated public edit/update routes. The API read path and other unrelated user-scoped endpoints were tested as controls and behaved correctly.

## Background

Job alerts let a user save a search (keywords, location, radius, job type, salary, frequency) and receive matching jobs by email. Each alert has:

- A long random token used in links (edit, cancel/unsubscribe) in emails.
- A saved-search record in the backend.

The token appears in the unsubscribe link of every alert email:

```
https://<job-site>/email_alerts/<token>/cancel
```

So any forwarded, shared, or leaked alert email discloses the token. The bug is that possession of this token is treated as full access to the alert object — including from unauthenticated routes — and the logged-in routes do not verify that the alert belongs to the signed-in user.

## Root Cause

- The logged-in edit/update/pause handlers look up the alert by token alone instead of scoping the lookup to the current user.
- The public edit/update handlers expose the same token-keyed operations with no session requirement.
- The recipient email address can be changed through the update handler without any confirmation or verification.
- Compare with the cancellation route, which was token-only by design (unsubscribe capability), but the edit/update actions were given the same token-only treatment without accounting for the extra read/write/email-change capabilities.

## How It Was Found

1. Created two own test accounts (A and B) and one alert each.
2. Noticed the alert edit URL was keyed by a token rather than a user-scoped object reference.
3. Signed in as A and opened B's alert edit URL. The form pre-filled B's alert data while the footer showed A's account — cross-account read.
4. Changed B's keywords as A and saved. Signed in as B and confirmed the alert had been modified — cross-account write.
5. Tested the same token on the pause/toggle route; A could pause B's alert.
6. Tested the public (no-login) edit route with B's token: it returned B's email address, keywords and location without cookies.
7. Tested the public update route with `_method=patch`: it persisted attacker-chosen values and allowed changing the alert's recipient email address without verification.
8. Re-ran the whole flow with fresh alerts and new accounts to rule out session mix-ups.

## Reproduction (Redacted)

### Logged-in cross-account access

1. Account A creates an alert; note its edit link: `https://<job-site>/account/email_alerts/<token>/edit`.
2. Sign out completely, then sign in as account B.
3. Open A's edit URL while signed in as B.
   - The form is pre-filled with A's keywords/location (e.g. role, city).
   - The page footer shows B's account, mixed with A's alert data.
4. Change the keywords to a unique test value and save.
5. Sign back in as A. A's alert now shows the attacker-chosen keywords.
6. Reverse the direction (B opens A's alert) to confirm it is symmetric.

### Pause/toggle abuse

With A's session and B's alert token:

```
POST /account/email_alerts/<B-token>/toggle
_method=put
```

B's saved search flipped from enabled to paused and B's alert emails stopped. Restored afterwards.

### Unauthenticated read/write/re-address

1. With a fresh cookie jar and no login:

   ```
   GET https://<job-site>/email_alerts/<B-token>/edit
   ```

   Returns `200` and a form containing B's email address, keywords and location.

2. Take the CSRF token from the form and submit:

   ```
   POST https://<job-site>/email_alerts/<B-token>
   _method=patch
   email_alert[query]=<attacker value>
   email_alert[raw_location]=<location>
   email_alert[radius]=25
   email_alert[frequency]=daily
   ```

   Returns `200`. A brand-new no-login cookie jar reading the same URL sees the attacker's value — persistent unauthenticated write.

3. The same request with `email_alert[email]=<attacker address>` changes the alert's recipient address. A fresh no-login session reads the new address; no verification is sent to the old or new address.

The alert was restored to its original state after testing.

## Controls / Negative Results

- The token is a 20-character URL-safe random value (~120 bits), so it is not enumerable.
- Mobile API user/saved_search endpoints were correctly scoped (`403`/`404` for other users).
- Header spoofing (`X-User-ID`, `X-Candidate-ID`, etc.) was rejected.
- A supposed mass-assignment of `email_alert[email]` on the logged-in route was accepted by the parser but not persisted there; the public update route was the one that changed the recipient.
- An unauthenticated create endpoint existed, but it used double opt-in and left the alert paused until email confirmation, so it was not itself a spam or token-disclosure primitive.

## Impact

- **Confidentiality:** disclosure of the subscriber's email address and job-search preferences (keywords, location, radius, frequency) without any account.
- **Integrity:** an attacker can rewrite or pause another user's alert; alert email subject lines and content then reflect attacker-chosen search terms, creating content injection into the program's branded emails.
- **Email redirection:** future alert emails can be sent to an attacker-chosen address without verification; the real owner stops receiving them.
- **Precondition:** the attacker must know the alert token. Because it is present in every alert email's unsubscribe link, forwarded or leaked emails are enough — which is realistic for job alerts that users share or forward.

## Severity Reasoning

- Bugcrowd VRT: Broken Access Control (BAC) > Insecure Direct Object Reference (IDOR) > Modify/View Sensitive Information.
- Data sensitivity is low-to-moderate: location and job interests, plus the subscriber email on the public route.
- Token is unguessable, so CVSS with token as a precondition is around medium (`AC:H`); treating the token as obtainable through shared emails raises it further.

## Recommended Fix

- Scope every alert lookup to the current user, e.g. `current_user.email_alerts.find_by!(token: params[:id])`, matching the existing scoped behaviour elsewhere.
- Remove the unauthenticated edit/update routes entirely; keep token-only access limited to the unsubscribe action.
- If a capability URL is required, scope it per action (read-only vs unsubscribe), expire it, and never allow email-address changes from it.
- Require verification to both the old and new email address for any recipient change.
- Add regression tests: user A cannot read/update/pause user B's alert via logged-in or public routes.

## Lessons / Defensive Notes

- Tokens in unsubscribe links are capability tokens; treat them as untrusted identifiers and never let one token unlock more than the single action it was issued for.
- IDOR testing should include both the authenticated routes and any "public"/magic-link variants of the same feature.
- Adding a functionality (edit/update, changing recipient email) onto an existing token-gated route (unsubscribe) can silently expand the capability surface.

> **Redacted:** alert tokens, email addresses, exact hostnames/paths beyond the generic route shapes shown, reproduction captures, and researcher account details. Status: duplicate.
