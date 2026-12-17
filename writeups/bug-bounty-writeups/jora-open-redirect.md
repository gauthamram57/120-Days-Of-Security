# Jora — Open Redirect in Help Center Login Chained to Trusted-Domain File Delivery

**Program:** Jora  
**Platform:** Bugcrowd  
**Class:** Open Redirect → Trusted-Domain File Delivery  
**Status:** Duplicate  
**Severity:** P4 suggested by VRT (severity escalation requested based on the delivery chain)

---

## Summary

The Help Center login endpoint accepts a `return_to` parameter that is not validated against same-origin paths. Separately, the unauthenticated support request form allows anyone to attach a file and generates a public attachment URL before the ticket is ever submitted.

Chaining these two behaviours lets an attacker upload a file anonymously, use its generated attachment URL as the `return_to` target on the Help Center login page, and send a victim a link whose visible origin is the program's own support domain. After the victim signs in — or immediately, if they already have a support session — the browser is forwarded to the attacker's uploaded file and the file downloads automatically without an off-domain warning.

This is more than a generic nuisance redirect: the entire flow stays on the program's own branded infrastructure, so the victim never sees an external hostname.

## Background

Help Center login flows commonly accept a `return_to` (or equivalent) parameter so users land back on the page they came from after authenticating. If the value is not restricted to relative paths or a same-origin allowlist, it becomes an open redirect.

Help Center "submit a request" forms also commonly support attachments. In this case the attachment was uploaded and given a public URL before the request was submitted, which turned the support form into an unauthenticated file-hosting primitive on the same Zendesk-branded infrastructure.

## How It Was Found

1. Reviewed the Help Center authentication flow and noticed the login endpoint accepted a `return_to` parameter.
2. Tested whether external URLs were accepted; the value was reflected into the post-login redirect without validation.
3. While looking for a way to make the redirect land on a file hosted under the program's own brand, tested the unauthenticated "Submit a request" form and observed that attaching a file generated a public attachment link before the ticket was submitted.
4. Combined the two: uploaded a harmless plain-text test file, took the generated attachment URL, URL-encoded it, and supplied it as the `return_to` value on the login endpoint.
5. Signed in with a researcher-created test account and confirmed the uploaded file downloaded automatically with no interstitial or off-domain warning.

All testing used a researcher-created test account and a harmless test file. No real customer account, ticket, or data was touched.

## Reproduction (Redacted)

1. Open the Help Center's unauthenticated support request form: `https://<program-help-center>/<locale>/requests/new`.
2. Fill in a subject and description, attach any test file, and **do not** submit the ticket.
3. Copy the attachment preview link. It resolves to the program's Zendesk attachment domain, e.g. `https://<zendesk-brand>/attachments/token/<token>/?name=<filename>`.
4. URL-encode that attachment URL and append it as `return_to` on the Help Center login endpoint: `https://<program-help-center>/access/login?return_to=<url-encoded attachment URL>`.
5. Create/sign in with a normal Help Center account.
6. With the session active, open the crafted login URL.
7. **Observed:** the browser is carried through sign-in directly to the attacker's file URL and the file downloads automatically.
8. **Expected:** `return_to` should accept only relative paths or an explicit allowlist of Help Center paths; external URLs, including same-brand attachment links, should be rejected.

## Why This Matters

The default VRT rating for a GET-based open redirect assumes a victim is sent to an external attacker domain, which many users notice in the address bar. That is not what happens here:

- The initial link points at the program's own Help Center login page.
- The redirect target is also on the program's own Zendesk brand.
- The victim never sees an external hostname or an off-domain warning.
- The download happens with zero additional clicks after authentication (or zero clicks at all for an already-signed-in user).

The result is a reliable trusted-domain file-delivery primitive — functionally closer to content spoofing / unrestricted file delivery than a standard open redirect.

## Impact

- An attacker can distribute links that appear to stay entirely on the program's trusted support infrastructure.
- Any file type can be delivered to victims after a normal-looking sign-in flow.
- Useful for phishing, malware delivery, or social engineering where a trusted-brand download is far more convincing than an external link.

## Recommended Fix

- Restrict `return_to` on the login endpoint (and any other auth/redirect endpoints) to relative paths or an explicit allowlist of Help Center article/ticket paths.
- Reject full external URLs, including URLs on same-brand attachment-token hosts.
- Consider disabling or gating public attachment links on unsubmitted ticket forms.
- If attachment previews are required before submission, make the links short-lived and authenticated.

## Lessons / Defensive Notes

- Open redirects become materially more impactful when chained with a file-hosting primitive on the same brand. Review redirect sinks together with any upload/attachment flows that generate public URLs.
- Validate redirect targets by parsing the URL and checking the host against an allowlist; string-prefix checks and "contains the domain" checks are bypassable.
- Any "preview" URL created before an object is submitted should be treated as untrusted input and scoped to a session or short expiry.

> **Redacted:** exact hostnames, endpoint paths, parameter values, attachment URLs, reproduction captures, and researcher/test account details. The original submission was marked as a duplicate; this writeup is kept for learning purposes.
