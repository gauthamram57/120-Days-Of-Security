# Open Redirect in support.jora.com login (`return_to`) allows unauthenticated delivery of attacker-hosted files via trusted Jora domain

**Platform:** Bugcrowd  
**Program:** Jora  
**Submission ID:** `a2911be8-1ca2-44cc-b517-4be457e1b547`  
**Submitted:** 01 Dec 2026 05:26:01 GMT+0  
**Status:** New — submission currently blocked (awaiting researcher response with PoC evidence)  
**Target:** `*.jora.com` — `https://support.jora.com/access/login`  
**VRT:** Unvalidated Redirects and Forwards > Open Redirect > GET-Based (P4 default; severity escalation requested based on the delivery chain)

---

## Description

`support.jora.com` is Jora's Zendesk-hosted Help Center. Its login endpoint, `support.jora.com/access/login`, accepts a `return_to` parameter that is not restricted to same-origin paths. Separately, the "Submit a request" form on this same Help Center lets anyone attach a file and generates a public attachment URL before the ticket is ever submitted — no account or approval needed.

Chaining the two: an attacker uploads a file to the unauthenticated request form, copies the generated attachment URL (e.g. `https://jobseekerau.zendesk.com/attachments/token/<token>/?name=<filename>`), and sets it as the `return_to` value on `support.jora.com/access/login`. The resulting link visibly points at `support.jora.com`, a domain the victim already trusts, but once the victim signs in (or is already signed in with an existing support session), they are automatically forwarded to the attacker's hosted file and it downloads with no further interaction or warning.

I confirmed this end-to-end: after creating a test account and signing in to `support.jora.com`, opening the crafted URL caused the uploaded test file to download automatically, with no interstitial or off-domain warning shown.

**Impact:** an attacker can host any file on Jora's own branded support subdomain and distribute a link that appears to go to `support.jora.com` throughout — nothing in the URL or redirect chain exposes the external drop. This is a reliable trusted-domain file-delivery vector, not a theoretical redirect.

## Steps to Reproduce

1. Go to `https://support.jora.com/hc/en-us/requests/new`.
2. Fill in any subject/description, attach any file, do **not** click Submit.
3. Right-click the attachment preview and copy its link — it resolves to Jora's Zendesk brand, e.g. `https://jobseekerau.zendesk.com/attachments/token/<token>/?name=<filename>`.
4. URL-encode that link and append it as `return_to` on the Help Center login endpoint: `https://support.jora.com/access/login?return_to=<url-encoded attachment URL>`.
5. Sign up for a free account at `https://support.jora.com/hc/en-us` and sign in.
6. With that session active, open the URL from step 4.

**Expected:** `return_to` is validated against `support.jora.com` / Zendesk Help Center paths only, or the user lands on a generic Help Center page.

**Actual:** the browser is carried straight through sign-in to the attacker's file URL and the file downloads automatically.

## Recommended Fix

Restrict `return_to` on `support.jora.com/access/login` (and any other Zendesk auth/redirect endpoints) to relative paths or an explicit allowlist of `support.jora.com` Help Center article/ticket paths, rejecting full external URLs including same-brand attachment-token URLs. Additionally, consider disabling or gating public attachment links on unsubmitted ticket forms.

> Note: the PoC used a harmless, non-malicious plain-text file — no real payload was delivered to any third party, and no real Jora customer account, ticket, or data was touched; only a researcher-created test account was used.

## Severity Justification

The VRT's default P4 rating for "Open Redirect > GET-Based" assumes the only outcome is a victim landing on an attacker's own, separately-hosted domain — something most users are trained to notice in the address bar. That is not what happens here. The redirect target in this chain is not an external domain at all: it is a file hosted on Jora's own Zendesk brand (`jobseekerau.zendesk.com`), reached through Jora's own login flow (`support.jora.com/access/login`). At no point does the browser show the victim anything other than Jora-owned infrastructure. The attacker does not need the victim to trust a foreign URL — only to trust Jora, which they already do.

This was reproduced as a complete, working attack, not a theoretical redirect: a file was uploaded anonymously, turned into a `return_to` target, and automatically downloaded to a signed-in test account with zero additional clicks or warnings after authentication. That is a one-click (or zero-click, for anyone with an existing session) malicious file delivery primitive running entirely under Jora's own brand — functionally equivalent to a content-spoofing / unrestricted file delivery issue layered on top of the redirect, not just a nuisance redirect.

Given that the demonstrated impact is automatic delivery of an attacker-chosen file to an authenticated user with no trust indicator ever broken, I'd ask that this be evaluated on the actual chain and impact rather than the VRT's generic Open Redirect default.

## Submission Activity

- **2026-12-01 05:26 UTC:** GauthamRam57 created the submission.
- **2026-12-02 00:59 UTC:** Bugcrowd triager (`relic_bugcrowd`) requested a proof-of-concept link, screenshots or video demonstrating the redirect; submission blocked pending researcher response.

> **Disclosure note:** this engagement does not allow public disclosure. Do not publish this writeup outside the report repository until the program permits disclosure.
