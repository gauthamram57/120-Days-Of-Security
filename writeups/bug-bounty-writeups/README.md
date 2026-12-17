# Bug Bounty Writeups

Submitted vulnerability reports and writeups.

| # | Program / Product | Platform | Report / Case | Class | Severity | Status | Writeup |
|---|---|---|---|---|---|---|---|
| 1 | Jora | Bugcrowd | `a2911be8-1ca2-44cc-b517-4be457e1b547` | Open redirect → trusted-domain file delivery | P4 suggested (escalation requested) | New / blocked awaiting PoC evidence | [writeup](./bugcrowd-jora-open-redirect-support.md) |
| 2 | Microsoft .NET / ASP.NET Core SignalR | MSRC | VULN-285756 | Security feature bypass / elevation of privilege (CWE-863) | High (CVSS 8.1 claimed) | Submitted — awaiting triage | [writeup](./msrc-microsoft-signalr-identity-bypass-vuln-285756.md) |
| 3 | Microsoft .NET / ASP.NET Core StaticAssets | MSRC | VULN-285955 | Security feature bypass / unauthenticated asset read (CWE-863) | High (CVSS 7.5 claimed) | Submitted — awaiting triage | [writeup](./msrc-microsoft-staticassets-auth-bypass-vuln-285955.md) |
| 4 | Whatnot | HackerOne | #4284895 | IDOR / broken object-level authorization | Medium (H1 4.3) | Submitted — New/Open (private) | [writeup](./hackerone-whatnot-idor-cancelled-livestreams.md) |
| 5 | Inspectorio (RISE) | HackerOne | #4285337 | Arbitrary file read / cross-tenant object signing (CWE-862) | Medium (CVSS 6.5) | Submitted — New/Open (private) | [writeup](./hackerone-inspectorio-cross-tenant-file-read.md) |

> **Disclosure note:** Several reports are private or under program non-disclosure policies (HackerOne private reports, Bugcrowd Jora). Keep this repository private or obtain program permission before publishing any report content.
