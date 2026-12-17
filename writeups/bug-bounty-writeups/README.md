# Bug Bounty Writeups

Redacted summaries of submitted and reported findings. Program name, platform, class, severity and status are kept; endpoint paths, hostnames, identifiers, tokens, credentials, sample data and reproduction details are redacted.

| # | Program | Platform | Class | Severity | Status | Writeup |
|---|---|---|---|---|---|---|
| 1 | Jora | Bugcrowd | Open redirect → trusted-domain file delivery | P4 suggested (escalation requested) | Submitted — awaiting PoC follow-up | [writeup](./jora-open-redirect.md) |
| 2 | Jora | Bugcrowd | Email alert IDOR / broken access control | — | Draft — blocked pending review | [writeup](./jora-email-idor.md) |
| 3 | AS Watson (Superdrug / Savers) | Intigriti | Unauthenticated configuration disclosure | — | Validated — redacted | [writeup](./aswatson-superdrug-config-disclosure.md) |
| 4 | Acko | — | Customer data exposure via backend call-center endpoint | — | Reported — redacted | [writeup](./acko-customer-data-exposure.md) |
| 5 | Microsoft .NET (SignalR) | MSRC | Security feature bypass / elevation of privilege | High (CVSS 8.1 claimed) | Submitted — awaiting triage | [writeup](./microsoft-signalr-report.md) |
| 6 | Microsoft .NET (StaticAssets) | MSRC | Security feature bypass / unauthenticated asset read | High (CVSS 7.5 claimed) | Submitted — awaiting triage | [writeup](./microsoft-staticassets-report.md) |
| 7 | Whatnot | HackerOne | IDOR / broken object-level authorization | Medium | Submitted — new/open (private) | [writeup](./whatnot-idor.md) |
| 8 | Inspectorio (RISE) | HackerOne | Cross-tenant arbitrary file read | Medium | Submitted — new/open (private) | [writeup](./inspectorio-file-read.md) |

> **Disclosure note:** Several reports are private or under program non-disclosure policies. Keep this repository private or obtain program permission before publishing any report content.
